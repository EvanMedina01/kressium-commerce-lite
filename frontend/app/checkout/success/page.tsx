'use client'

import { motion } from 'framer-motion'
import { useRouter } from 'next/navigation'
import { useEffect, useState } from 'react'

export default function SuccessPage() {
  const router = useRouter()
  const [orderInfo, setOrderInfo] = useState<any>(null)

  useEffect(() => {
    // Get order info from localStorage
    const savedOrder = localStorage.getItem('lastOrder')
    if (savedOrder) {
      setOrderInfo(JSON.parse(savedOrder))
      // Clear after reading
      localStorage.removeItem('lastOrder')
    } else {
      // If no order info, redirect to home
      router.push('/')
    }
  }, [router])

  if (!orderInfo) {
    return null
  }

  const orderNumber = orderInfo.orderNumber

  return (
    <div className="min-h-screen bg-background flex items-center justify-center p-4">
      <motion.div
        initial={{ scale: 0.9, opacity: 0 }}
        animate={{ scale: 1, opacity: 1 }}
        transition={{ duration: 0.5 }}
        className="max-w-2xl w-full"
      >
        <div className="bg-card rounded-2xl p-8 md:p-12 border border-border shadow-2xl text-center">
          {/* Success Icon */}
          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.2, type: 'spring', stiffness: 200 }}
            className="mb-6"
          >
            <div className="w-24 h-24 mx-auto bg-gradient-to-br from-green-500 to-emerald-600 rounded-full flex items-center justify-center">
              <svg className="w-12 h-12 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={3} d="M5 13l4 4L19 7" />
              </svg>
            </div>
          </motion.div>

          {/* Title */}
          <motion.h1
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.3 }}
            className="text-4xl md:text-5xl font-bold text-foreground mb-4"
          >
            ¡Compra Exitosa!
          </motion.h1>

          {/* Description */}
          <motion.p
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 }}
            className="text-lg text-muted-foreground mb-8"
          >
            Tu pedido ha sido procesado correctamente. Recibirás un correo de confirmación en breve.
          </motion.p>

          {/* Order Number */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.5 }}
            className="bg-muted/50 rounded-xl p-6 mb-8"
          >
            <p className="text-sm text-muted-foreground mb-2">Número de Orden</p>
            <p className="text-3xl font-bold bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent font-mono">
              {orderNumber}
            </p>
          </motion.div>

          {/* Info Cards */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.6 }}
            className="grid md:grid-cols-3 gap-4 mb-8"
          >
            <div className="bg-muted/30 rounded-lg p-4">
              <svg className="w-8 h-8 mx-auto mb-2 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
              </svg>
              <p className="text-xs text-muted-foreground">Confirmación enviada</p>
              <p className="text-sm font-semibold text-foreground">Por email</p>
            </div>
            <div className="bg-muted/30 rounded-lg p-4">
              <svg className="w-8 h-8 mx-auto mb-2 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path d="M9 17a2 2 0 11-4 0 2 2 0 014 0zM19 17a2 2 0 11-4 0 2 2 0 014 0z" />
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16V6a1 1 0 00-1-1H4a1 1 0 00-1 1v10a1 1 0 001 1h1m8-1a1 1 0 01-1 1H9m4-1V8a1 1 0 011-1h2.586a1 1 0 01.707.293l3.414 3.414a1 1 0 01.293.707V16a1 1 0 01-1 1h-1m-6-1a1 1 0 001 1h1M5 17a2 2 0 104 0m-4 0a2 2 0 114 0m6 0a2 2 0 104 0m-4 0a2 2 0 114 0" />
              </svg>
              <p className="text-xs text-muted-foreground">Tiempo estimado</p>
              <p className="text-sm font-semibold text-foreground">3-5 días hábiles</p>
            </div>
            <div className="bg-muted/30 rounded-lg p-4">
              <svg className="w-8 h-8 mx-auto mb-2 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
              <p className="text-xs text-muted-foreground">Rastreo disponible</p>
              <p className="text-sm font-semibold text-foreground">En 24 horas</p>
            </div>
          </motion.div>

          {/* Actions */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.7 }}
            className="flex flex-col sm:flex-row gap-4"
          >
            <motion.button
              onClick={() => router.push('/')}
              className="flex-1 bg-gradient-to-r from-primary to-accent text-primary-foreground py-4 rounded-xl font-bold shadow-lg hover:shadow-xl transition-shadow"
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
            >
              Continuar Comprando
            </motion.button>
            <motion.button
              onClick={() => alert(`Seguimiento del pedido ${orderNumber} - Funcionalidad próximamente`)}
              className="flex-1 bg-muted hover:bg-muted/80 text-foreground py-4 rounded-xl font-bold transition-colors"
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
            >
              Rastrear Pedido
            </motion.button>
          </motion.div>

          {/* Additional Info */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.8 }}
            className="mt-8 pt-6 border-t border-border"
          >
            <p className="text-sm text-muted-foreground">
              ¿Tienes preguntas? Contáctanos en{' '}
              <a href="mailto:info@kressium.com" className="text-primary hover:text-accent font-semibold">
                info@kressium.com
              </a>{' '}
              o llámanos al{' '}
              <a href="tel:+15551234567" className="text-primary hover:text-accent font-semibold">
                +1 (555) 123-4567
              </a>
            </p>
          </motion.div>
        </div>

        {/* Confetti Effect */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: [0, 1, 0] }}
          transition={{ duration: 2, times: [0, 0.5, 1] }}
          className="absolute inset-0 pointer-events-none"
        >
          {[...Array(20)].map((_, i) => (
            <motion.div
              key={i}
              initial={{ y: -20, x: Math.random() * window.innerWidth, opacity: 1 }}
              animate={{
                y: window.innerHeight + 20,
                rotate: Math.random() * 360,
                opacity: 0
              }}
              transition={{
                duration: 2 + Math.random() * 2,
                delay: Math.random() * 0.5
              }}
              className="absolute w-3 h-3 rounded-full"
              style={{
                background: `hsl(${Math.random() * 360}, 70%, 60%)`
              }}
            />
          ))}
        </motion.div>
      </motion.div>
    </div>
  )
}
