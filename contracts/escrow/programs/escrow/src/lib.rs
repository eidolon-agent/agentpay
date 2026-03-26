use anchor_lang::prelude::*;

declare_id!("Fg6PaFpoGXkYsidMpWTK6W2BeZ7FEfcYkg476zPFsLnS");

#[program]
pub mod escrow {
    use super::*;

    pub fn initialize_escrow(
        ctx: Context<InitializeEscrow>,
        amount: u64,
        vendor_pubkey: Pubkey,
        session_key: [u8; 32],
    ) -> Result<()> {
        let escrow = &mut ctx.accounts.escrow;
        escrow.agent_wallet = *ctx.accounts.agent.signer().key;
        escrow.vendor_wallet = vendor_pubkey;
        escrow.session_key = session_key;
        escrow.amount_locked = amount;
        escrow.created_at = Clock::get()?.unix_timestamp;
        escrow.status = EscrowStatus::Locked;
        Ok(())
    }

    pub fn release_escrow(ctx: Context<ReleaseEscrow>) -> Result<()> {
        let escrow = &mut ctx.accounts.escrow;
        require!(escrow.amount_locked > 0, ErrorCode::InvalidAmount);
        require!(escrow.status == EscrowStatus::Locked, ErrorCode::InvalidStatus);
        
        escrow.status = EscrowStatus::Released;
        
        // Transfer funds to vendor
        let transfer_amount = escrow.amount_locked;
        **escrow.vendee.to_account_mut().try_borrow_mut_lamports()? -= transfer_amount;
        **escrow.agent.to_account_mut().try_borrow_mut_lamports()? += transfer_amount;
        
        Ok(())
    }

    pub fn refund_escrow(ctx: Context<RefundEscrow>) -> Result<()> {
        let escrow = &mut ctx.accounts.escrow;
        require!(escrow.amount_locked > 0, ErrorCode::InvalidAmount);
        require!(escrow.status == EscrowStatus::Locked, ErrorCode::InvalidStatus);
        
        escrow.status = EscrowStatus::Refunded;
        // Transfer back to agent
        // ... (implementation details)
        Ok(())
    }
}

#[derive(Accounts)]
pub struct InitializeEscrow<'info> {
    #[account(init)]
    pub escrow: Account<'info, Escrow>,
    #[account(mut)]
    pub agent: Signer<'info>,
    pub system_program: Program<'info, System>,
}

#[derive(Accounts)]
pub struct ReleaseEscrow<'info> {
    #[account(mut)]
    pub escrow: Account<'info, Escrow>,
    pub vendor: Signer<'info>,
}

#[derive(Accounts)]
pub struct RefundEscrow<'info> {
    #[account(mut)]
    pub escrow: Account<'info, Escrow>,
    pub agent: Signer<'info>,
}

#[account]
pub struct Escrow {
    pub agent_wallet: Pubkey,
    pub vendor_wallet: Pubkey,
    pub session_key: [u8; 32],
    pub amount_locked: u64,
    pub created_at: i64,
    pub status: EscrowStatus,
    pub metadata_hash: String,
}

#[derive(AnchorSerialize, AnchorDeserialize, Clone, PartialEq)]
pub enum EscrowStatus {
    Locked,
    Released,
    Refunded,
    Disputed,
}

#[error_code]
pub enum ErrorCode {
    #[msg("Invalid amount")]
    InvalidAmount,
    #[msg("Invalid status for operation")]
    InvalidStatus,
    #[msg("Session key mismatch")]
    SessionKeyMismatch,
}
