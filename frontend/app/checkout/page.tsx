'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import { useCart } from '@/contexts/CartContext'
import { useRouter } from 'next/navigation'
import Image from 'next/image'

interface FormData {
  // Personal Info
  firstName: string
  lastName: string
  email: string
  phone: string

  // Shipping Address
  street: string
  city: string
  state: string
  postalCode: string
  country: string
  additionalInfo: string

  // Payment
  cardNumber: string
  cardName: string
  expiryDate: string
  cvv: string
}

export default function CheckoutPage() {
  const { items, getTotalPrice, clearCart } = useCart()
  const router = useRouter()
  const [step, setStep] = useState(1) // 1: Info, 2: Payment
  const [processing, setProcessing] = useState(false)
  const [formData, setFormData] = useState<FormData>({
    firstName: '',
    lastName: '',
    email: '',
    phone: '',
    street: '',
    city: '',
    state: '',
    postalCode: '',
    country: 'US',
    additionalInfo: '',
    cardNumber: '',
    cardName: '',
    expiryDate: '',
    cvv: '',
  })

  const [errors, setErrors] = useState<Partial<FormData>>({})

  // Redirect if cart is empty
  if (items.length === 0 && !processing) {
    router.push('/')
    return null
  }

  const validateStep1 = () => {
    const newErrors: Partial<FormData> = {}

    if (!formData.firstName.trim()) newErrors.firstName = 'Nombre requerido'
    if (!formData.lastName.trim()) newErrors.lastName = 'Apellido requerido'
    if (!formData.email.trim()) newErrors.email = 'Email requerido'
    else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email)) {
      newErrors.email = 'Email inválido'
    }
    if (!formData.phone.trim()) newErrors.phone = 'Teléfono requerido'
    if (!formData.street.trim()) newErrors.street = 'Dirección requerida'
    if (!formData.city.trim()) newErrors.city = 'Ciudad requerida'
    if (!formData.state.trim()) newErrors.state = 'Estado/Provincia requerido'
    if (!formData.postalCode.trim()) newErrors.postalCode = 'Código postal requerido'

    setErrors(newErrors)
    return Object.keys(newErrors).length === 0
  }

  const validateStep2 = () => {
    const newErrors: Partial<FormData> = {}

    const cardNum = formData.cardNumber.replace(/\s/g, '')
    if (!cardNum) newErrors.cardNumber = 'Número de tarjeta requerido'
    else if (cardNum.length < 13 || cardNum.length > 19) {
      newErrors.cardNumber = 'Número de tarjeta inválido'
    }

    if (!formData.cardName.trim()) newErrors.cardName = 'Nombre en tarjeta requerido'

    if (!formData.expiryDate) newErrors.expiryDate = 'Fecha de vencimiento requerida'
    else if (!/^\d{2}\/\d{2}$/.test(formData.expiryDate)) {
      newErrors.expiryDate = 'Formato MM/AA'
    }

    if (!formData.cvv) newErrors.cvv = 'CVV requerido'
    else if (formData.cvv.length < 3 || formData.cvv.length > 4) {
      newErrors.cvv = 'CVV inválido'
    }

    setErrors(newErrors)
    return Object.keys(newErrors).length === 0
  }

  const handleNextStep = () => {
    if (step === 1 && validateStep1()) {
      setStep(2)
    }
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()

    if (!validateStep2()) return

    setProcessing(true)

    try {
      const API_BASE = 'http://localhost:8000/api/v1'

      // 1. Create customer
      const customerResponse = await fetch(`${API_BASE}/customers`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          email: formData.email,
          first_name: formData.firstName,
          last_name: formData.lastName,
          phone: formData.phone,
        })
      })

      if (!customerResponse.ok) {
        throw new Error('Error al crear el cliente')
      }

      const customer = await customerResponse.json()
      const customerId = customer.id

      // 2. Create cart and add items
      const cartResponse = await fetch(`${API_BASE}/carts/customer/${customerId}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
      })

      if (!cartResponse.ok) {
        throw new Error('Error al crear el carrito')
      }

      const cart = await cartResponse.json()
      const cartId = cart.id

      // 3. Add all items to cart
      for (const item of items) {
        await fetch(`${API_BASE}/carts/${cartId}/items`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            product_id: item.id,
            quantity: item.quantity,
          })
        })
      }

      // 4. Checkout - Create order
      const checkoutResponse = await fetch(`${API_BASE}/carts/${cartId}/checkout`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          street: formData.street,
          city: formData.city,
          state: formData.state,
          postal_code: formData.postalCode,
          country: formData.country,
          additional_info: formData.additionalInfo || '',
          shipping_method: 'standard',
        })
      })

      if (!checkoutResponse.ok) {
        throw new Error('Error al procesar el checkout')
      }

      const checkoutResult = await checkoutResponse.json()
      const orderId = checkoutResult.order.id

      // 5. Process payment
      const paymentResponse = await fetch(`${API_BASE}/orders/${orderId}/pay`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          payment_method_token: `card_${formData.cardNumber.replace(/\s/g, '').slice(-4)}_${Date.now()}`,
        })
      })

      if (!paymentResponse.ok) {
        throw new Error('Error al procesar el pago')
      }

      const paymentResult = await paymentResponse.json()

      // Success! Save order info and redirect
      localStorage.setItem('lastOrder', JSON.stringify({
        orderId: paymentResult.order.id,
        orderNumber: `KRS-${orderId.slice(0, 8).toUpperCase()}`,
        total: paymentResult.order.total.amount,
        customerEmail: formData.email,
        customerName: `${formData.firstName} ${formData.lastName}`,
      }))

      clearCart()
      router.push('/checkout/success')

    } catch (error) {
      console.error('Error en el checkout:', error)
      alert('Hubo un error al procesar tu pedido. Por favor intenta de nuevo.')
      setProcessing(false)
    }
  }

  const handleInputChange = (field: keyof FormData, value: string) => {
    setFormData(prev => ({ ...prev, [field]: value }))
    // Clear error for this field
    if (errors[field]) {
      setErrors(prev => ({ ...prev, [field]: undefined }))
    }
  }

  const formatCardNumber = (value: string) => {
    const v = value.replace(/\s+/g, '').replace(/[^0-9]/gi, '')
    const matches = v.match(/\d{4,16}/g)
    const match = (matches && matches[0]) || ''
    const parts = []

    for (let i = 0, len = match.length; i < len; i += 4) {
      parts.push(match.substring(i, i + 4))
    }

    if (parts.length) {
      return parts.join(' ')
    } else {
      return value
    }
  }

  const formatExpiryDate = (value: string) => {
    const v = value.replace(/\s+/g, '').replace(/[^0-9]/gi, '')
    if (v.length >= 2) {
      return v.slice(0, 2) + '/' + v.slice(2, 4)
    }
    return v
  }

  const subtotal = getTotalPrice()
  const shipping = subtotal > 1000 ? 0 : 50
  const tax = subtotal * 0.16 // 16% IVA
  const total = subtotal + shipping + tax

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="bg-card border-b border-border py-4">
        <div className="container mx-auto px-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-gradient-to-br from-primary to-accent rounded-lg flex items-center justify-center">
                <span className="text-primary-foreground font-bold text-xl">K</span>
              </div>
              <div>
                <h1 className="text-xl font-bold text-foreground">Checkout</h1>
                <p className="text-xs text-muted-foreground">Finaliza tu compra</p>
              </div>
            </div>
            <button
              onClick={() => router.push('/')}
              className="text-muted-foreground hover:text-foreground transition text-sm"
            >
              ← Volver a la tienda
            </button>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-4 py-8">
        <div className="grid lg:grid-cols-3 gap-8">
          {/* Form Section */}
          <div className="lg:col-span-2">
            {/* Progress Steps */}
            <div className="mb-8">
              <div className="flex items-center justify-between mb-4">
                <div className="flex items-center space-x-2">
                  <div className={`w-8 h-8 rounded-full flex items-center justify-center font-bold ${
                    step >= 1 ? 'bg-gradient-to-r from-primary to-accent text-primary-foreground' : 'bg-muted text-muted-foreground'
                  }`}>
                    1
                  </div>
                  <span className={`font-semibold ${step >= 1 ? 'text-foreground' : 'text-muted-foreground'}`}>
                    Información
                  </span>
                </div>
                <div className="flex-1 h-1 mx-4 bg-muted">
                  <div className={`h-full transition-all duration-300 ${
                    step >= 2 ? 'w-full bg-gradient-to-r from-primary to-accent' : 'w-0'
                  }`} />
                </div>
                <div className="flex items-center space-x-2">
                  <div className={`w-8 h-8 rounded-full flex items-center justify-center font-bold ${
                    step >= 2 ? 'bg-gradient-to-r from-primary to-accent text-primary-foreground' : 'bg-muted text-muted-foreground'
                  }`}>
                    2
                  </div>
                  <span className={`font-semibold ${step >= 2 ? 'text-foreground' : 'text-muted-foreground'}`}>
                    Pago
                  </span>
                </div>
              </div>
            </div>

            {/* Step 1: Personal Info & Shipping */}
            {step === 1 && (
              <motion.div
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                className="space-y-6"
              >
                <div className="bg-card rounded-xl p-6 border border-border">
                  <h2 className="text-2xl font-bold text-foreground mb-6">Información Personal</h2>
                  <div className="grid md:grid-cols-2 gap-4">
                    <div>
                      <label className="block text-sm font-semibold text-foreground mb-2">
                        Nombre *
                      </label>
                      <input
                        type="text"
                        value={formData.firstName}
                        onChange={(e) => handleInputChange('firstName', e.target.value)}
                        className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                          errors.firstName ? 'border-red-500' : 'border-transparent'
                        } focus:border-primary outline-none transition`}
                        placeholder="Juan"
                      />
                      {errors.firstName && (
                        <p className="text-red-500 text-xs mt-1">{errors.firstName}</p>
                      )}
                    </div>
                    <div>
                      <label className="block text-sm font-semibold text-foreground mb-2">
                        Apellido *
                      </label>
                      <input
                        type="text"
                        value={formData.lastName}
                        onChange={(e) => handleInputChange('lastName', e.target.value)}
                        className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                          errors.lastName ? 'border-red-500' : 'border-transparent'
                        } focus:border-primary outline-none transition`}
                        placeholder="Pérez"
                      />
                      {errors.lastName && (
                        <p className="text-red-500 text-xs mt-1">{errors.lastName}</p>
                      )}
                    </div>
                    <div>
                      <label className="block text-sm font-semibold text-foreground mb-2">
                        Email *
                      </label>
                      <input
                        type="email"
                        value={formData.email}
                        onChange={(e) => handleInputChange('email', e.target.value)}
                        className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                          errors.email ? 'border-red-500' : 'border-transparent'
                        } focus:border-primary outline-none transition`}
                        placeholder="juan@example.com"
                      />
                      {errors.email && (
                        <p className="text-red-500 text-xs mt-1">{errors.email}</p>
                      )}
                    </div>
                    <div>
                      <label className="block text-sm font-semibold text-foreground mb-2">
                        Teléfono *
                      </label>
                      <input
                        type="tel"
                        value={formData.phone}
                        onChange={(e) => handleInputChange('phone', e.target.value)}
                        className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                          errors.phone ? 'border-red-500' : 'border-transparent'
                        } focus:border-primary outline-none transition`}
                        placeholder="+1 (555) 123-4567"
                      />
                      {errors.phone && (
                        <p className="text-red-500 text-xs mt-1">{errors.phone}</p>
                      )}
                    </div>
                  </div>
                </div>

                <div className="bg-card rounded-xl p-6 border border-border">
                  <h2 className="text-2xl font-bold text-foreground mb-6">Dirección de Envío</h2>
                  <div className="space-y-4">
                    <div>
                      <label className="block text-sm font-semibold text-foreground mb-2">
                        Calle y Número *
                      </label>
                      <input
                        type="text"
                        value={formData.street}
                        onChange={(e) => handleInputChange('street', e.target.value)}
                        className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                          errors.street ? 'border-red-500' : 'border-transparent'
                        } focus:border-primary outline-none transition`}
                        placeholder="Av. Principal #123"
                      />
                      {errors.street && (
                        <p className="text-red-500 text-xs mt-1">{errors.street}</p>
                      )}
                    </div>
                    <div className="grid md:grid-cols-2 gap-4">
                      <div>
                        <label className="block text-sm font-semibold text-foreground mb-2">
                          Ciudad *
                        </label>
                        <input
                          type="text"
                          value={formData.city}
                          onChange={(e) => handleInputChange('city', e.target.value)}
                          className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                            errors.city ? 'border-red-500' : 'border-transparent'
                          } focus:border-primary outline-none transition`}
                          placeholder="Ciudad de México"
                        />
                        {errors.city && (
                          <p className="text-red-500 text-xs mt-1">{errors.city}</p>
                        )}
                      </div>
                      <div>
                        <label className="block text-sm font-semibold text-foreground mb-2">
                          Estado/Provincia *
                        </label>
                        <input
                          type="text"
                          value={formData.state}
                          onChange={(e) => handleInputChange('state', e.target.value)}
                          className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                            errors.state ? 'border-red-500' : 'border-transparent'
                          } focus:border-primary outline-none transition`}
                          placeholder="CDMX"
                        />
                        {errors.state && (
                          <p className="text-red-500 text-xs mt-1">{errors.state}</p>
                        )}
                      </div>
                    </div>
                    <div className="grid md:grid-cols-2 gap-4">
                      <div>
                        <label className="block text-sm font-semibold text-foreground mb-2">
                          Código Postal *
                        </label>
                        <input
                          type="text"
                          value={formData.postalCode}
                          onChange={(e) => handleInputChange('postalCode', e.target.value)}
                          className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                            errors.postalCode ? 'border-red-500' : 'border-transparent'
                          } focus:border-primary outline-none transition`}
                          placeholder="01000"
                        />
                        {errors.postalCode && (
                          <p className="text-red-500 text-xs mt-1">{errors.postalCode}</p>
                        )}
                      </div>
                      <div>
                        <label className="block text-sm font-semibold text-foreground mb-2">
                          País *
                        </label>
                        <select
                          value={formData.country}
                          onChange={(e) => handleInputChange('country', e.target.value)}
                          className="w-full px-4 py-3 rounded-lg bg-muted border-2 border-transparent focus:border-primary outline-none transition"
                        >
                          <option value="US">Estados Unidos</option>
                          <option value="MX">México</option>
                          <option value="CA">Canadá</option>
                        </select>
                      </div>
                    </div>
                    <div>
                      <label className="block text-sm font-semibold text-foreground mb-2">
                        Información Adicional (Opcional)
                      </label>
                      <textarea
                        value={formData.additionalInfo}
                        onChange={(e) => handleInputChange('additionalInfo', e.target.value)}
                        className="w-full px-4 py-3 rounded-lg bg-muted border-2 border-transparent focus:border-primary outline-none transition resize-none"
                        rows={3}
                        placeholder="Referencias, instrucciones de entrega, etc."
                      />
                    </div>
                  </div>
                </div>

                <motion.button
                  onClick={handleNextStep}
                  className="w-full bg-gradient-to-r from-primary to-accent text-primary-foreground py-4 rounded-xl font-bold text-lg shadow-lg hover:shadow-xl transition-shadow"
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                >
                  Continuar al Pago →
                </motion.button>
              </motion.div>
            )}

            {/* Step 2: Payment */}
            {step === 2 && (
              <motion.div
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                className="space-y-6"
              >
                <div className="bg-card rounded-xl p-6 border border-border">
                  <h2 className="text-2xl font-bold text-foreground mb-6">Información de Pago</h2>
                  <form onSubmit={handleSubmit} className="space-y-4">
                    <div>
                      <label className="block text-sm font-semibold text-foreground mb-2">
                        Número de Tarjeta *
                      </label>
                      <input
                        type="text"
                        value={formData.cardNumber}
                        onChange={(e) => handleInputChange('cardNumber', formatCardNumber(e.target.value))}
                        maxLength={19}
                        className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                          errors.cardNumber ? 'border-red-500' : 'border-transparent'
                        } focus:border-primary outline-none transition font-mono`}
                        placeholder="1234 5678 9012 3456"
                      />
                      {errors.cardNumber && (
                        <p className="text-red-500 text-xs mt-1">{errors.cardNumber}</p>
                      )}
                    </div>

                    <div>
                      <label className="block text-sm font-semibold text-foreground mb-2">
                        Nombre en la Tarjeta *
                      </label>
                      <input
                        type="text"
                        value={formData.cardName}
                        onChange={(e) => handleInputChange('cardName', e.target.value.toUpperCase())}
                        className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                          errors.cardName ? 'border-red-500' : 'border-transparent'
                        } focus:border-primary outline-none transition uppercase`}
                        placeholder="JUAN PÉREZ"
                      />
                      {errors.cardName && (
                        <p className="text-red-500 text-xs mt-1">{errors.cardName}</p>
                      )}
                    </div>

                    <div className="grid grid-cols-2 gap-4">
                      <div>
                        <label className="block text-sm font-semibold text-foreground mb-2">
                          Fecha de Vencimiento *
                        </label>
                        <input
                          type="text"
                          value={formData.expiryDate}
                          onChange={(e) => handleInputChange('expiryDate', formatExpiryDate(e.target.value))}
                          maxLength={5}
                          className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                            errors.expiryDate ? 'border-red-500' : 'border-transparent'
                          } focus:border-primary outline-none transition font-mono`}
                          placeholder="MM/AA"
                        />
                        {errors.expiryDate && (
                          <p className="text-red-500 text-xs mt-1">{errors.expiryDate}</p>
                        )}
                      </div>
                      <div>
                        <label className="block text-sm font-semibold text-foreground mb-2">
                          CVV *
                        </label>
                        <input
                          type="text"
                          value={formData.cvv}
                          onChange={(e) => handleInputChange('cvv', e.target.value.replace(/\D/g, ''))}
                          maxLength={4}
                          className={`w-full px-4 py-3 rounded-lg bg-muted border-2 ${
                            errors.cvv ? 'border-red-500' : 'border-transparent'
                          } focus:border-primary outline-none transition font-mono`}
                          placeholder="123"
                        />
                        {errors.cvv && (
                          <p className="text-red-500 text-xs mt-1">{errors.cvv}</p>
                        )}
                      </div>
                    </div>

                    <div className="bg-muted/50 p-4 rounded-lg mt-6">
                      <p className="text-sm text-muted-foreground flex items-center">
                        <svg className="w-5 h-5 mr-2 text-green-500" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                        </svg>
                        Tu información está protegida con encriptación SSL
                      </p>
                    </div>

                    <div className="flex gap-4 mt-6">
                      <motion.button
                        type="button"
                        onClick={() => setStep(1)}
                        className="flex-1 bg-muted text-foreground py-4 rounded-xl font-bold transition-colors hover:bg-muted/80"
                        whileHover={{ scale: 1.02 }}
                        whileTap={{ scale: 0.98 }}
                      >
                        ← Volver
                      </motion.button>
                      <motion.button
                        type="submit"
                        disabled={processing}
                        className="flex-1 bg-gradient-to-r from-primary to-accent text-primary-foreground py-4 rounded-xl font-bold text-lg shadow-lg hover:shadow-xl transition-shadow disabled:opacity-50"
                        whileHover={{ scale: processing ? 1 : 1.02 }}
                        whileTap={{ scale: processing ? 1 : 0.98 }}
                      >
                        {processing ? 'Procesando...' : `Pagar $${total.toFixed(2)}`}
                      </motion.button>
                    </div>
                  </form>
                </div>
              </motion.div>
            )}
          </div>

          {/* Order Summary */}
          <div className="lg:col-span-1">
            <div className="bg-card rounded-xl p-6 border border-border sticky top-4">
              <h2 className="text-xl font-bold text-foreground mb-4">Resumen del Pedido</h2>

              <div className="space-y-3 mb-6 max-h-64 overflow-y-auto">
                {items.map((item) => (
                  <div key={item.id} className="flex gap-3">
                    <div className="relative w-16 h-16 rounded-lg overflow-hidden bg-muted flex-shrink-0">
                      {item.image_url ? (
                        <Image
                          src={item.image_url}
                          alt={item.name}
                          fill
                          className="object-cover"
                        />
                      ) : (
                        <div className="w-full h-full flex items-center justify-center">
                          <span className="text-2xl opacity-20">📦</span>
                        </div>
                      )}
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="font-semibold text-sm text-foreground line-clamp-1">
                        {item.name}
                      </p>
                      <p className="text-xs text-muted-foreground">
                        Cantidad: {item.quantity}
                      </p>
                      <p className="text-sm font-bold text-primary">
                        ${(parseFloat(item.price.amount) * item.quantity).toFixed(2)}
                      </p>
                    </div>
                  </div>
                ))}
              </div>

              <div className="space-y-2 pt-4 border-t border-border">
                <div className="flex justify-between text-sm">
                  <span className="text-muted-foreground">Subtotal:</span>
                  <span className="font-semibold text-foreground">${subtotal.toFixed(2)}</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-muted-foreground">Envío:</span>
                  <span className="font-semibold text-foreground">
                    {shipping === 0 ? 'Gratis' : `$${shipping.toFixed(2)}`}
                  </span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-muted-foreground">IVA (16%):</span>
                  <span className="font-semibold text-foreground">${tax.toFixed(2)}</span>
                </div>
                <div className="flex justify-between pt-3 border-t border-border">
                  <span className="font-bold text-foreground">Total:</span>
                  <span className="text-2xl font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">
                    ${total.toFixed(2)} USD
                  </span>
                </div>
              </div>

              {shipping === 0 && (
                <div className="mt-4 p-3 bg-green-500/10 border border-green-500/20 rounded-lg">
                  <p className="text-sm text-green-600 font-semibold flex items-center">
                    <svg className="w-4 h-4 mr-2" fill="currentColor" viewBox="0 0 20 20">
                      <path d="M8 16.5a1.5 1.5 0 11-3 0 1.5 1.5 0 013 0zM15 16.5a1.5 1.5 0 11-3 0 1.5 1.5 0 013 0z" />
                      <path d="M3 4a1 1 0 00-1 1v10a1 1 0 001 1h1.05a2.5 2.5 0 014.9 0H10a1 1 0 001-1V5a1 1 0 00-1-1H3zM14 7a1 1 0 00-1 1v6.05A2.5 2.5 0 0115.95 16H17a1 1 0 001-1v-5a1 1 0 00-.293-.707l-2-2A1 1 0 0015 7h-1z" />
                    </svg>
                    ¡Envío gratis en compras mayores a $1,000!
                  </p>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
