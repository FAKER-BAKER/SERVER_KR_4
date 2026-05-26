from alembic import op
import sqlalchemy as sa

def upgrade():
    op.add_column('products', sa.Column('description', sa.String(), 
                  server_default='Описание отсутствует', nullable=False))

def downgrade():
    op.drop_column('products', 'description')