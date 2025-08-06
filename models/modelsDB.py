from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, LargeBinary, func
from sqlalchemy.orm import relationship
from DB.conexion import Base
from sqlalchemy import UniqueConstraint

class Role(Base):
    __tablename__ = 'tbroles'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False, unique=True)
    users = relationship("User", back_populates="role")

class User(Base):
    __tablename__ = 'tbusers'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), nullable=False, unique=True)
    email = Column(String(100), nullable=False, unique=True)
    password = Column(String(100), nullable=False)
    role_id = Column(Integer, ForeignKey("tbroles.id"), nullable=False, default=2)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
 
    role = relationship("Role", back_populates="users")
    posts = relationship("Post", back_populates="user")
    comments = relationship("Comment", back_populates="user")

class Post(Base):
    __tablename__ = 'tbposts'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('tbusers.id')) 
    created_at = Column(DateTime, default=func.now())
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    image = Column(LargeBinary) 
    likes = Column(Integer, default=0)
    dislikes = Column(Integer, default=0)

    user = relationship("User", back_populates="posts")
    comments = relationship("Comment", back_populates="post", cascade="all, delete-orphan")

class Comment(Base):
    __tablename__ = 'tbcomments'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    post_id = Column(Integer, ForeignKey('tbposts.id')) 
    user_id = Column(Integer, ForeignKey('tbusers.id')) 
    created_at = Column(DateTime, default=func.now())
    description = Column(String, nullable=False)
    likes = Column(Integer, default=0)
    dislikes = Column(Integer, default=0)
    
    post = relationship("Post", back_populates="comments")
    user = relationship("User", back_populates="comments")

class NewsLike(Base):
    __tablename__ = 'tbnewslikes'
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('tbusers.id'))
    post_id = Column(Integer, ForeignKey('tbposts.id'))
    
    __table_args__ = (UniqueConstraint('user_id', 'post_id', name='unique_user_news_like'),)
    
    user = relationship("User")
    post = relationship("Post")

class NewsDislike(Base):
    __tablename__ = 'tbnewsdislikes'
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('tbusers.id'))
    post_id = Column(Integer, ForeignKey('tbposts.id'))
    
    __table_args__ = (UniqueConstraint('user_id', 'post_id', name='unique_user_news_dislike'),)
    
    user = relationship("User")
    post = relationship("Post")

class CommentLike(Base):
    __tablename__ = 'tbcommentlikes'
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('tbusers.id'))
    comment_id = Column(Integer, ForeignKey('tbcomments.id'))

    __table_args__ = (UniqueConstraint('user_id', 'comment_id', name='unique_user_comment_like'),)

    user = relationship("User")
    comment = relationship("Comment")

class CommentDislike(Base):
    __tablename__ = 'tbcommentdislikes'
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('tbusers.id'))
    comment_id = Column(Integer, ForeignKey('tbcomments.id'))

    __table_args__ = (UniqueConstraint('user_id', 'comment_id', name='unique_user_comment_dislike'),)

    user = relationship("User")
    comment = relationship("Comment")