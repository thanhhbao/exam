import * as M from '@radix-ui/react-dropdown-menu'
import type { ReactNode } from 'react'
import { cn } from '@/lib/utils'

export const Menu = M.Root
export const MenuTrigger = M.Trigger

export function MenuContent({ children, className }: { children: ReactNode; className?: string }) {
  return (
    <M.Portal>
      <M.Content align="end" sideOffset={6} className={cn('z-50 min-w-40 rounded-lg border bg-card p-1 shadow-lg', className)}>
        {children}
      </M.Content>
    </M.Portal>
  )
}

export function MenuItem({ children, onSelect, danger, className }: { children: ReactNode; onSelect: () => void; danger?: boolean; className?: string }) {
  return (
    <M.Item
      onSelect={onSelect}
      className={cn(
        'flex cursor-pointer items-center gap-2 rounded-md px-2.5 py-1.5 text-[13px] outline-none data-[highlighted]:bg-muted',
        danger && 'text-danger', className,
      )}
    >
      {children}
    </M.Item>
  )
}
