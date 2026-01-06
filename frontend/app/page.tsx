'use client'

import { useEffect, useState, useRef } from 'react'
import { motion, useInView, AnimatePresence } from 'framer-motion'
import Image from 'next/image'
import { useCart } from '@/contexts/CartContext'
import CartDrawer from '@/components/CartDrawer'

interface Product {
  id: string
  sku: string
  name: string
  price: {
    amount: string
    currency: string
  }
  stock: number
  description: string
  category: string
  image_url?: string
  weight?: number
}

export default function Home() {
  const [products, setProducts] = useState<Product[]>([])
  const [loading, setLoading] = useState(true)
  const [selectedCategory, setSelectedCategory] = useState<string>('all')
  const [selectedProduct, setSelectedProduct] = useState<Product | null>(null)
  const [cartOpen, setCartOpen] = useState(false)
  const catalogRef = useRef<HTMLElement>(null)
  const heroRef = useRef(null)
  const isHeroInView = useInView(heroRef, { once: true })
  const { addToCart, getTotalItems, isInCart } = useCart()

  useEffect(() => {
    fetchProducts()
  }, [])

  const fetchProducts = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/v1/products')
      const data = await response.json()
      setProducts(data)
    } catch (error) {
      console.error('Error fetching products:', error)
    } finally {
      setLoading(false)
    }
  }

  const scrollToCatalog = () => {
    catalogRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }

  const categories = ['all', ...new Set(products.map(p => p.category))]
  const filteredProducts = selectedCategory === 'all'
    ? products
    : products.filter(p => p.category === selectedCategory)

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <motion.header
        initial={{ y: -100 }}
        animate={{ y: 0 }}
        transition={{ duration: 0.6, ease: "easeOut" }}
        className="bg-card backdrop-blur-md border-b border-border sticky top-0 z-50 shadow-lg"
      >
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <motion.div
              className="flex items-center space-x-3"
              whileHover={{ scale: 1.02 }}
              transition={{ type: "spring", stiffness: 400 }}
            >
              <div className="w-12 h-12 bg-gradient-to-br from-primary to-accent rounded-xl flex items-center justify-center shadow-lg">
                <span className="text-primary-foreground font-bold text-2xl">K</span>
              </div>
              <div>
                <h1 className="text-2xl font-bold text-foreground">Kressium Commerce</h1>
                <p className="text-sm text-muted-foreground">Suministros Industriales</p>
              </div>
            </motion.div>
            <div className="flex items-center gap-6">
              <nav className="hidden md:flex space-x-6">
                <motion.a
                  whileHover={{ scale: 1.05, color: "hsl(var(--primary))" }}
                  href="#productos"
                  className="text-muted-foreground hover:text-foreground transition font-medium"
                >
                  Productos
                </motion.a>
                <motion.a
                  whileHover={{ scale: 1.05, color: "hsl(var(--primary))" }}
                  href="#categorias"
                  className="text-muted-foreground hover:text-foreground transition font-medium"
                >
                  Categorías
                </motion.a>
                <motion.a
                  whileHover={{ scale: 1.05, color: "hsl(var(--primary))" }}
                  href="#contacto"
                  className="text-muted-foreground hover:text-foreground transition font-medium"
                >
                  Contacto
                </motion.a>
              </nav>

              {/* Cart Button */}
              <motion.button
                onClick={() => setCartOpen(true)}
                className="relative p-2 rounded-lg hover:bg-muted transition"
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.95 }}
              >
                <svg className="w-6 h-6 text-foreground" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.293 2.293c-.63.63-.184 1.707.707 1.707H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z" />
                </svg>
                {getTotalItems() > 0 && (
                  <motion.span
                    initial={{ scale: 0 }}
                    animate={{ scale: 1 }}
                    className="absolute -top-1 -right-1 bg-gradient-to-r from-primary to-accent text-primary-foreground text-xs font-bold rounded-full w-5 h-5 flex items-center justify-center shadow-lg"
                  >
                    {getTotalItems()}
                  </motion.span>
                )}
              </motion.button>
            </div>
          </div>
        </div>
      </motion.header>

      {/* Hero Section */}
      <section ref={heroRef} className="relative py-20 px-4 overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-br from-primary/5 via-accent/5 to-primary/5" />
        <div className="container mx-auto text-center relative z-10">
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={isHeroInView ? { opacity: 1, y: 0 } : { opacity: 0, y: 30 }}
            transition={{ duration: 0.8, ease: "easeOut" }}
          >
            <motion.h2
              className="text-5xl md:text-6xl lg:text-7xl font-bold text-foreground mb-6"
              initial={{ opacity: 0, y: 20 }}
              animate={isHeroInView ? { opacity: 1, y: 0 } : { opacity: 0, y: 20 }}
              transition={{ duration: 0.8, delay: 0.2 }}
            >
              Soluciones Industriales
              <br />
              <span className="bg-gradient-to-r from-primary via-accent to-primary bg-clip-text text-transparent">
                de Primera Calidad
              </span>
            </motion.h2>
            <motion.p
              className="text-xl md:text-2xl text-muted-foreground mb-10 max-w-3xl mx-auto"
              initial={{ opacity: 0, y: 20 }}
              animate={isHeroInView ? { opacity: 1, y: 0 } : { opacity: 0, y: 20 }}
              transition={{ duration: 0.8, delay: 0.4 }}
            >
              Importación y distribución de equipos industriales, refacciones y componentes de alto rendimiento
            </motion.p>
            <motion.button
              onClick={scrollToCatalog}
              className="group relative inline-flex items-center space-x-3 bg-gradient-to-r from-primary to-accent px-8 py-4 rounded-xl text-primary-foreground font-bold text-lg shadow-2xl overflow-hidden"
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              initial={{ opacity: 0, y: 20 }}
              animate={isHeroInView ? { opacity: 1, y: 0 } : { opacity: 0, y: 20 }}
              transition={{ duration: 0.8, delay: 0.6 }}
            >
              <span className="relative z-10">Explorar Catálogo</span>
              <motion.span
                className="relative z-10"
                animate={{ x: [0, 5, 0] }}
                transition={{ repeat: Infinity, duration: 1.5 }}
              >
                →
              </motion.span>
              <motion.div
                className="absolute inset-0 bg-gradient-to-r from-accent to-primary"
                initial={{ x: '100%' }}
                whileHover={{ x: 0 }}
                transition={{ duration: 0.3 }}
              />
            </motion.button>
          </motion.div>

          {/* Decorative elements */}
          <motion.div
            className="absolute top-10 left-10 w-20 h-20 bg-primary/10 rounded-full blur-xl"
            animate={{
              scale: [1, 1.2, 1],
              opacity: [0.3, 0.5, 0.3]
            }}
            transition={{ repeat: Infinity, duration: 4 }}
          />
          <motion.div
            className="absolute bottom-10 right-10 w-32 h-32 bg-accent/10 rounded-full blur-xl"
            animate={{
              scale: [1, 1.3, 1],
              opacity: [0.3, 0.5, 0.3]
            }}
            transition={{ repeat: Infinity, duration: 5, delay: 1 }}
          />
        </div>
      </section>

      {/* Stats Section */}
      <section className="py-12 px-4 bg-muted/30">
        <div className="container mx-auto">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {[
              { number: '500+', label: 'Productos', delay: 0 },
              { number: '15+', label: 'Categorías', delay: 0.2 },
              { number: '24/7', label: 'Soporte', delay: 0.4 }
            ].map((stat, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.6, delay: stat.delay }}
                className="text-center p-6 rounded-xl bg-card border border-border shadow-lg"
              >
                <motion.h3
                  className="text-4xl md:text-5xl font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent mb-2"
                  whileHover={{ scale: 1.1 }}
                >
                  {stat.number}
                </motion.h3>
                <p className="text-muted-foreground font-medium">{stat.label}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* Category Filter */}
      <section ref={catalogRef} id="categorias" className="py-12 px-4">
        <div className="container mx-auto">
          <motion.h3
            className="text-3xl font-bold text-center mb-8 text-foreground"
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
          >
            Categorías de Productos
          </motion.h3>
          <div className="flex flex-wrap gap-3 justify-center">
            {categories.map((category, index) => (
              <motion.button
                key={category}
                onClick={() => setSelectedCategory(category)}
                className={`px-6 py-3 rounded-xl text-sm font-semibold transition-all ${
                  selectedCategory === category
                    ? 'bg-gradient-to-r from-primary to-accent text-primary-foreground shadow-lg scale-105'
                    : 'bg-card text-muted-foreground hover:bg-muted border border-border'
                }`}
                initial={{ opacity: 0, scale: 0.8 }}
                whileInView={{ opacity: 1, scale: 1 }}
                viewport={{ once: true }}
                transition={{ duration: 0.3, delay: index * 0.05 }}
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.95 }}
              >
                {category === 'all' ? 'Todos los Productos' : category}
              </motion.button>
            ))}
          </div>
        </div>
      </section>

      {/* Products Grid */}
      <section id="productos" className="py-8 px-4 pb-20">
        <div className="container mx-auto">
          {loading ? (
            <div className="text-center py-20">
              <motion.div
                className="inline-block rounded-full h-16 w-16 border-4 border-muted border-t-primary"
                animate={{ rotate: 360 }}
                transition={{ repeat: Infinity, duration: 1, ease: "linear" }}
              />
              <p className="text-muted-foreground mt-4 font-medium">Cargando productos...</p>
            </div>
          ) : (
            <motion.div
              className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6"
              layout
            >
              <AnimatePresence mode="popLayout">
                {filteredProducts.map((product, index) => (
                  <motion.div
                    key={product.id}
                    layout
                    initial={{ opacity: 0, scale: 0.9 }}
                    animate={{ opacity: 1, scale: 1 }}
                    exit={{ opacity: 0, scale: 0.9 }}
                    transition={{ duration: 0.3, delay: index * 0.05 }}
                    whileHover={{ y: -8, transition: { duration: 0.2 } }}
                    className="bg-card rounded-2xl overflow-hidden border border-border shadow-lg hover:shadow-2xl transition-shadow group"
                  >
                    {/* Product Image */}
                    <div className="relative aspect-square bg-gradient-to-br from-muted to-card overflow-hidden">
                      {product.image_url ? (
                        <Image
                          src={product.image_url}
                          alt={product.name}
                          fill
                          className="object-cover group-hover:scale-110 transition-transform duration-500"
                        />
                      ) : (
                        <div className="absolute inset-0 flex items-center justify-center">
                          <span className="text-7xl opacity-20">📦</span>
                        </div>
                      )}
                      <div className="absolute inset-0 bg-gradient-to-t from-black/50 to-transparent opacity-0 group-hover:opacity-100 transition-opacity" />

                      {/* Stock Badge */}
                      <motion.div
                        className="absolute top-3 right-3"
                        initial={{ scale: 0 }}
                        animate={{ scale: 1 }}
                        transition={{ delay: 0.2 + index * 0.05 }}
                      >
                        <span className={`text-xs px-3 py-1.5 rounded-full font-bold shadow-lg ${
                          product.stock > 10
                            ? 'bg-green-500 text-white'
                            : product.stock > 0
                            ? 'bg-accent text-primary-foreground'
                            : 'bg-red-500 text-white'
                        }`}>
                          {product.stock > 0 ? `Stock: ${product.stock}` : 'Agotado'}
                        </span>
                      </motion.div>
                    </div>

                    {/* Product Info */}
                    <div className="p-5">
                      <div className="flex items-start justify-between mb-3">
                        <span className="text-xs text-primary font-mono font-semibold bg-primary/10 px-2 py-1 rounded">
                          {product.sku}
                        </span>
                      </div>

                      <h3 className="text-foreground font-bold text-lg mb-2 line-clamp-2 min-h-[3.5rem] group-hover:text-primary transition-colors">
                        {product.name}
                      </h3>

                      <p className="text-muted-foreground text-sm mb-4 line-clamp-2 min-h-[2.5rem]">
                        {product.description}
                      </p>

                      <div className="space-y-3 pt-4 border-t border-border">
                        <div className="flex items-center justify-between">
                          <div>
                            <span className="text-2xl font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">
                              ${parseFloat(product.price.amount).toFixed(2)}
                            </span>
                            <span className="text-muted-foreground text-sm ml-1">
                              {product.price.currency}
                            </span>
                          </div>
                          <motion.button
                            onClick={() => setSelectedProduct(product)}
                            className="text-primary hover:text-accent text-sm font-semibold transition"
                            whileHover={{ scale: 1.05 }}
                            whileTap={{ scale: 0.95 }}
                          >
                            Ver Detalles →
                          </motion.button>
                        </div>
                        <motion.button
                          onClick={() => {
                            addToCart(product)
                            setCartOpen(true)
                          }}
                          disabled={product.stock === 0}
                          className="w-full bg-gradient-to-r from-primary to-accent hover:from-accent hover:to-primary text-primary-foreground px-4 py-2.5 rounded-lg text-sm font-bold transition-all shadow-md hover:shadow-lg disabled:opacity-50 disabled:cursor-not-allowed"
                          whileHover={{ scale: product.stock > 0 ? 1.02 : 1 }}
                          whileTap={{ scale: product.stock > 0 ? 0.98 : 1 }}
                        >
                          {product.stock > 0 ? '🛒 Agregar al Carrito' : 'Agotado'}
                        </motion.button>
                      </div>
                    </div>
                  </motion.div>
                ))}
              </AnimatePresence>
            </motion.div>
          )}

          {!loading && filteredProducts.length === 0 && (
            <motion.div
              className="text-center py-20"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
            >
              <p className="text-muted-foreground text-xl font-medium">
                No se encontraron productos en esta categoría
              </p>
            </motion.div>
          )}
        </div>
      </section>

      {/* Product Detail Modal */}
      <AnimatePresence>
        {selectedProduct && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 bg-black/60 backdrop-blur-sm z-50 flex items-center justify-center p-4"
            onClick={() => setSelectedProduct(null)}
          >
            <motion.div
              initial={{ scale: 0.9, opacity: 0 }}
              animate={{ scale: 1, opacity: 1 }}
              exit={{ scale: 0.9, opacity: 0 }}
              transition={{ type: "spring", duration: 0.5 }}
              className="bg-card rounded-2xl max-w-4xl w-full max-h-[90vh] overflow-y-auto shadow-2xl border border-border"
              onClick={(e) => e.stopPropagation()}
            >
              <div className="grid md:grid-cols-2 gap-6">
                {/* Image */}
                <div className="relative aspect-square bg-gradient-to-br from-muted to-card">
                  {selectedProduct.image_url ? (
                    <Image
                      src={selectedProduct.image_url}
                      alt={selectedProduct.name}
                      fill
                      className="object-cover"
                    />
                  ) : (
                    <div className="absolute inset-0 flex items-center justify-center">
                      <span className="text-9xl opacity-20">📦</span>
                    </div>
                  )}
                </div>

                {/* Details */}
                <div className="p-8">
                  <div className="flex items-start justify-between mb-4">
                    <span className="text-sm text-primary font-mono font-semibold bg-primary/10 px-3 py-1.5 rounded">
                      {selectedProduct.sku}
                    </span>
                    <motion.button
                      onClick={() => setSelectedProduct(null)}
                      className="text-muted-foreground hover:text-foreground transition"
                      whileHover={{ scale: 1.1, rotate: 90 }}
                      whileTap={{ scale: 0.9 }}
                    >
                      <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                      </svg>
                    </motion.button>
                  </div>

                  <h2 className="text-3xl font-bold text-foreground mb-4">
                    {selectedProduct.name}
                  </h2>

                  <div className="mb-6">
                    <span className={`inline-block text-sm px-4 py-2 rounded-full font-bold ${
                      selectedProduct.stock > 10
                        ? 'bg-green-500 text-white'
                        : selectedProduct.stock > 0
                        ? 'bg-accent text-primary-foreground'
                        : 'bg-red-500 text-white'
                    }`}>
                      {selectedProduct.stock > 0 ? `En stock: ${selectedProduct.stock} unidades` : 'Agotado'}
                    </span>
                  </div>

                  <p className="text-muted-foreground mb-6 leading-relaxed">
                    {selectedProduct.description}
                  </p>

                  <div className="space-y-3 mb-8 p-4 bg-muted/50 rounded-xl">
                    <div className="flex justify-between">
                      <span className="text-muted-foreground">Categoría:</span>
                      <span className="font-semibold text-foreground">{selectedProduct.category}</span>
                    </div>
                    {selectedProduct.weight && (
                      <div className="flex justify-between">
                        <span className="text-muted-foreground">Peso:</span>
                        <span className="font-semibold text-foreground">{selectedProduct.weight} kg</span>
                      </div>
                    )}
                  </div>

                  <div className="flex items-center justify-between pt-6 border-t border-border">
                    <div>
                      <p className="text-sm text-muted-foreground mb-1">Precio</p>
                      <span className="text-4xl font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">
                        ${parseFloat(selectedProduct.price.amount).toFixed(2)}
                      </span>
                      <span className="text-muted-foreground ml-2">
                        {selectedProduct.price.currency}
                      </span>
                    </div>
                  </div>

                  <motion.button
                    onClick={() => {
                      addToCart(selectedProduct)
                      setSelectedProduct(null)
                      setCartOpen(true)
                    }}
                    disabled={selectedProduct.stock === 0}
                    className="w-full mt-6 bg-gradient-to-r from-primary to-accent text-primary-foreground py-4 rounded-xl font-bold text-lg shadow-lg hover:shadow-xl transition-shadow disabled:opacity-50 disabled:cursor-not-allowed"
                    whileHover={{ scale: selectedProduct.stock > 0 ? 1.02 : 1 }}
                    whileTap={{ scale: selectedProduct.stock > 0 ? 0.98 : 1 }}
                  >
                    {selectedProduct.stock > 0 ? '🛒 Agregar al Carrito' : 'Producto Agotado'}
                  </motion.button>
                </div>
              </div>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Footer */}
      <footer className="bg-card border-t border-border py-12 px-4">
        <div className="container mx-auto">
          <div className="grid md:grid-cols-3 gap-8 mb-8">
            <div>
              <h4 className="font-bold text-foreground mb-4">Kressium Commerce</h4>
              <p className="text-muted-foreground text-sm">
                Soluciones industriales de calidad con más de 10 años de experiencia en el mercado.
              </p>
            </div>
            <div>
              <h4 className="font-bold text-foreground mb-4">Enlaces</h4>
              <ul className="space-y-2 text-sm text-muted-foreground">
                <li><a href="#" className="hover:text-primary transition">Sobre Nosotros</a></li>
                <li><a href="#" className="hover:text-primary transition">Catálogo</a></li>
                <li><a href="#" className="hover:text-primary transition">Contacto</a></li>
              </ul>
            </div>
            <div>
              <h4 className="font-bold text-foreground mb-4">Contacto</h4>
              <ul className="space-y-2 text-sm text-muted-foreground">
                <li>Email: info@kressium.com</li>
                <li>Tel: +1 (555) 123-4567</li>
                <li>Horario: Lun-Vie 8AM-6PM</li>
              </ul>
            </div>
          </div>
          <div className="text-center pt-8 border-t border-border">
            <p className="text-muted-foreground text-sm">
              © 2026 Kressium Commerce Lite - Arquitectura Hexagonal/Clean
            </p>
            <p className="text-muted-foreground text-xs mt-2">
              Backend: FastAPI | Frontend: Next.js 14 | Animaciones: Framer Motion
            </p>
          </div>
        </div>
      </footer>

      {/* Cart Drawer */}
      <CartDrawer isOpen={cartOpen} onClose={() => setCartOpen(false)} />
    </div>
  )
}
