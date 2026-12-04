"""add month and check constraints to sale

Revision ID: 7cc13a5eee2a
Revises: fa58412b0302
Create Date: 2026-12-03 09:26:14.180984

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7cc13a5eee2a'
down_revision: Union[str, Sequence[str], None] = 'fa58412b0302'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Используем batch_alter_table для SQLite
    with op.batch_alter_table('sales') as batch_op:
        # Добавляем колонку с дефолтным значением
        batch_op.add_column(sa.Column('month', sa.String(length=7), nullable=False, server_default='2026-01'))
        
        # Добавляем CheckConstraints
        batch_op.create_check_constraint('ck_sales_revenue_positive', 'revenue > 0')
        batch_op.create_check_constraint('ck_sales_cost_non_negative', 'cost >= 0')
        batch_op.create_check_constraint('ck_sales_orders_positive', 'orders_count >= 1')


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table('sales') as batch_op:
        batch_op.drop_constraint('ck_sales_orders_positive', type_='check')
        batch_op.drop_constraint('ck_sales_cost_non_negative', type_='check')
        batch_op.drop_constraint('ck_sales_revenue_positive', type_='check')
        batch_op.drop_column('month')