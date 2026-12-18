"""update

Revision ID: 85da5e95ced7
Revises: be7e42e7ebe5
Create Date: 2026-11-16 17:31:49.782618

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '85da5e95ced7'
down_revision = 'be7e42e7ebe5'
branch_labels = None
depends_on = None


def _has_table(name: str) -> bool:
    bind = op.get_bind()
    return sa.inspect(bind).has_table(name)


def upgrade() -> None:
    # user 테이블이 이미 있으면(앞 마이그레이션이나 create_all이 만든 경우) 건너뜀
    if not _has_table('user'):
        op.create_table('user',
            sa.Column('id', sa.Integer(), nullable=False),
            sa.Column('username', sa.String(), nullable=False),
            sa.Column('password', sa.String(), nullable=False),
            sa.Column('email', sa.String(), nullable=False),
            sa.PrimaryKeyConstraint('id'),
            sa.UniqueConstraint('email'),
            sa.UniqueConstraint('username')
        )


def downgrade() -> None:
    # 이 마이그레이션이 만든 게 아닐 수도 있으니 지우지 않음
    pass