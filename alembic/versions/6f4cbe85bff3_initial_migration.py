# Заменить содержимое первого файла миграции
@"
from alembic import op
import sqlalchemy as sa

revision = '6f4cbe85bff3'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table('products',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('title', sa.String(), nullable=True),
        sa.Column('price', sa.Float(), nullable=True),
        sa.Column('count', sa.Integer(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_products_id', 'products', ['id'], unique=False)
    op.create_index('ix_products_title', 'products', ['title'], unique=False)

def downgrade():
    op.drop_index('ix_products_title', table_name='products')
    op.drop_index('ix_products_id', table_name='products')
    op.drop_table('products')
"@ | Out-File -FilePath "alembic\versions\6f4cbe85bff3_initial_migration.py" -Encoding utf8 -Force