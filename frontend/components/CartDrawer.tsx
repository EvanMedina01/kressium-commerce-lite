'use client'

import { motion, AnimatePresence } from 'framer-motion'
import { useCart } from '@/contexts/CartContext'
import Image from 'next/image'
import { useRouter } from 'next/navigation'

interface CartDrawerProps {
  isOpen: boolean
  onClose: () => void
}

export default function CartDrawer({ isOpen, onClose }: CartDrawerProps) {
  const { items, removeFromCart, updateQuantity, getTotalPrice, clearCart } = useCart()
  const router = useRouter()

  const handleCheckout = () => {
    onClose()
    router.push('/checkout')
  }

  return (
    <AnimatePresence>
      {isOpen && (
        <>
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={onClose}
            className="fixed inset-0 bg-black/60 backdrop-blur-sm z-50"
          />

          {/* Drawer */}
          <motion.div
            initial={{ x: '100%' }}
            animate={{ x: 0 }}
            exit={{ x: '100%' }}
            transition={{ type: 'spring', damping: 30, stiffness: 300 }}
            className="fixed right-0 top-0 h-full w-full max-w-md bg-card border-l border-border shadow-2xl z-50 flex flex-col"
          >
            {/* Header */}
            <div className="p-6 border-b border-border">
              <div className="flex items-center justify-between">
                <h2 className="text-2xl font-bold text-foreground">
                  Carrito de Compras
                </h2>
                <motion.button
                  onClick={onClose}
                  className="text-muted-foreground hover:text-foreground transition"
                  whileHover={{ scale: 1.1, rotate: 90 }}
                  whileTap={{ scale: 0.9 }}
                >
                  <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                  </svg>
                </motion.button>
              </div>
              {items.length > 0 && (
                <p className="text-sm text-muted-foreground mt-2">
                  {items.length} {items.length === 1 ? 'producto' : 'productos'}
                </p>
              )}
            </div>

            {/* Cart Items */}
            <div className="flex-1 overflow-y-auto p-6">
              {items.length === 0 ? (
                <div className="flex flex-col items-center justify-center h-full text-center">
                  <div className="text-6xl mb-4 opacity-20">🛒</div>
                  <p className="text-muted-foreground text-lg font-medium">
                    Tu carrito está vacío
                  </p>
                  <p className="text-muted-foreground text-sm mt-2">
                    Agrega productos para comenzar tu compra
                  </p>
                </div>
              ) : (
                <div className="space-y-4">
                  <AnimatePresence mode="popLayout">
                    {items.map((item) => (
                      <motion.div
                        key={item.id}
                        layout
                        initial={{ opacity: 0, x: 20 }}
                        animate={{ opacity: 1, x: 0 }}
                        exit={{ opacity: 0, x: -20 }}
                        className="bg-muted/50 rounded-xl p-4 border border-border"
                      >
                        <div className="flex gap-4">
                          {/* Image */}
                          <div className="relative w-20 h-20 rounded-lg overflow-hidden bg-gradient-to-br from-muted to-card flex-shrink-0">
                            {item.image_url ? (
                              <Image
                                src={item.image_url}
                                alt={item.name}
                                fill
                                className="object-cover"
                              />
                            ) : (
                              <div className="w-full h-full flex items-center justify-center">
                                <span className="text-3xl opacity-20">📦</span>
                              </div>
                            )}
                          </div>

                          {/* Details */}
                          <div className="flex-1 min-w-0">
                            <h3 className="font-semibold text-foreground text-sm line-clamp-2 mb-1">
                              {item.name}
                            </h3>
                            <p className="text-xs text-muted-foreground mb-2">
                              {item.sku}
                            </p>
                            <div className="flex items-center justify-between">
                              <span className="text-lg font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">
                                ${parseFloat(item.price.amount).toFixed(2)}
                              </span>

                              {/* Quantity Controls */}
                              <div className="flex items-center gap-2">
                                <motion.button
                                  onClick={() => updateQuantity(item.id, item.quantity - 1)}
                                  className="w-7 h-7 rounded-lg bg-muted hover:bg-primary/20 text-foreground flex items-center justify-center transition"
                                  whileHover={{ scale: 1.1 }}
                                  whileTap={{ scale: 0.9 }}
                                >
                                  -
                                </motion.button>
                                <span className="w-8 text-center font-semibold text-foreground">
                                  {item.quantity}
                                </span>
                                <motion.button
                                  onClick={() => updateQuantity(item.id, item.quantity + 1)}
                                  disabled={item.quantity >= item.stock}
                                  className="w-7 h-7 rounded-lg bg-muted hover:bg-primary/20 text-foreground flex items-center justify-center transition disabled:opacity-50 disabled:cursor-not-allowed"
                                  whileHover={{ scale: item.quantity < item.stock ? 1.1 : 1 }}
                                  whileTap={{ scale: item.quantity < item.stock ? 0.9 : 1 }}
                                >
                                  +
                                </motion.button>
                              </div>
                            </div>
                          </div>

                          {/* Remove Button */}
                          <motion.button
                            onClick={() => removeFromCart(item.id)}
                            className="text-red-500 hover:text-red-600 self-start"
                            whileHover={{ scale: 1.1 }}
                            whileTap={{ scale: 0.9 }}
                          >
                            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                            </svg>
                          </motion.button>
                        </div>

                        {/* Subtotal */}
                        <div className="mt-3 pt-3 border-t border-border flex justify-between text-sm">
                          <span className="text-muted-foreground">Subtotal:</span>
                          <span className="font-bold text-foreground">
                            ${(parseFloat(item.price.amount) * item.quantity).toFixed(2)} {item.price.currency}
                          </span>
                        </div>
                      </motion.div>
                    ))}
                  </AnimatePresence>
                </div>
              )}
            </div>

            {/* Footer */}
            {items.length > 0 && (
              <div className="p-6 border-t border-border bg-muted/30">
                <div className="space-y-3 mb-4">
                  <div className="flex justify-between text-sm">
                    <span className="text-muted-foreground">Subtotal:</span>
                    <span className="font-semibold text-foreground">
                      ${getTotalPrice().toFixed(2)} USD
                    </span>
                  </div>
                  <div className="flex justify-between text-sm">
                    <span className="text-muted-foreground">Envío:</span>
                    <span className="font-semibold text-foreground">
                      Calculado en checkout
                    </span>
                  </div>
                  <div className="flex justify-between pt-3 border-t border-border">
                    <span className="font-bold text-foreground">Total:</span>
                    <span className="text-2xl font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">
                      ${getTotalPrice().toFixed(2)} USD
                    </span>
                  </div>
                </div>

                <motion.button
                  onClick={handleCheckout}
                  className="w-full bg-gradient-to-r from-primary to-accent text-primary-foreground py-4 rounded-xl font-bold text-lg shadow-lg hover:shadow-xl transition-shadow"
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                >
                  Proceder al Checkout
                </motion.button>

                <motion.button
                  onClick={clearCart}
                  className="w-full mt-3 bg-muted hover:bg-destructive/20 text-muted-foreground hover:text-destructive py-3 rounded-xl font-semibold transition-colors"
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                >
                  Vaciar Carrito
                </motion.button>
              </div>
            )}
          </motion.div>
        </>
      )}
    </AnimatePresence>
  )
}
