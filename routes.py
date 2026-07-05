from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from middleware.application_middleware import default_dependency
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/users/')
async def get_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/user_id/')
async def get_users_user_id(request: Request, query: schemas.GetUsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(request: Request, raw_data: schemas.PostUsers, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/user_id/')
async def put_users_user_id(request: Request, raw_data: schemas.PutUsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/user_id/')
async def delete_users_user_id(request: Request, query: schemas.DeleteUsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v1/users/')
async def get_v1_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v1_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v1/users/user_id/')
async def get_v1_users_user_id(request: Request, query: schemas.GetV1UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v1_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v1/users/')
async def post_v1_users(request: Request, raw_data: schemas.PostV1Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v1_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v1/users/user_id/')
async def put_v1_users_user_id(request: Request, raw_data: schemas.PutV1UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v1_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v1/users/user_id/')
async def delete_v1_users_user_id(request: Request, query: schemas.DeleteV1UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v1_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v2/users/')
async def get_v2_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v2_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v2/users/user_id/')
async def get_v2_users_user_id(request: Request, query: schemas.GetV2UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v2_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v2/users/')
async def post_v2_users(request: Request, raw_data: schemas.PostV2Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v2_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v2/users/user_id/')
async def put_v2_users_user_id(request: Request, raw_data: schemas.PutV2UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v2_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v2/users/user_id/')
async def delete_v2_users_user_id(request: Request, query: schemas.DeleteV2UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v2_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v4/users/')
async def get_v4_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v4_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v3/users/')
async def get_v3_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v3_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v3/users/user_id/')
async def get_v3_users_user_id(request: Request, query: schemas.GetV3UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v3_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v3/users/')
async def post_v3_users(request: Request, raw_data: schemas.PostV3Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v3_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v3/users/user_id/')
async def put_v3_users_user_id(request: Request, raw_data: schemas.PutV3UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v3_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v3/users/user_id/')
async def delete_v3_users_user_id(request: Request, query: schemas.DeleteV3UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v3_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v4/users/user_id/')
async def get_v4_users_user_id(request: Request, query: schemas.GetV4UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v4_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v4/users/')
async def post_v4_users(request: Request, raw_data: schemas.PostV4Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v4_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v4/users/user_id/')
async def put_v4_users_user_id(request: Request, raw_data: schemas.PutV4UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v4_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v4/users/user_id/')
async def delete_v4_users_user_id(request: Request, query: schemas.DeleteV4UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v4_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v5/users/')
async def get_v5_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v5_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v5/users/user_id/')
async def get_v5_users_user_id(request: Request, query: schemas.GetV5UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v5_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v5/users/')
async def post_v5_users(request: Request, raw_data: schemas.PostV5Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v5_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v5/users/user_id/')
async def put_v5_users_user_id(request: Request, raw_data: schemas.PutV5UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v5_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v5/users/user_id/')
async def delete_v5_users_user_id(request: Request, query: schemas.DeleteV5UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v5_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v10/users/')
async def get_v10_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v10_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v10/users/user_id/')
async def get_v10_users_user_id(request: Request, query: schemas.GetV10UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v10_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v6/users/')
async def get_v6_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v6_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v8/users/')
async def get_v8_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v8_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v8/users/user_id/')
async def get_v8_users_user_id(request: Request, query: schemas.GetV8UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v8_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v8/users/')
async def post_v8_users(request: Request, raw_data: schemas.PostV8Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v8_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v9/users/')
async def get_v9_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v9_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v9/users/user_id/')
async def get_v9_users_user_id(request: Request, query: schemas.GetV9UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v9_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v9/users/')
async def post_v9_users(request: Request, raw_data: schemas.PostV9Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v9_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v6/users/user_id/')
async def get_v6_users_user_id(request: Request, query: schemas.GetV6UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v6_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v6/users/')
async def post_v6_users(request: Request, raw_data: schemas.PostV6Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v6_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v6/users/user_id/')
async def put_v6_users_user_id(request: Request, raw_data: schemas.PutV6UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v6_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v6/users/user_id/')
async def delete_v6_users_user_id(request: Request, query: schemas.DeleteV6UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v6_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v7/users/')
async def get_v7_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v7_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v7/users/user_id/')
async def get_v7_users_user_id(request: Request, query: schemas.GetV7UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v7_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v7/users/')
async def post_v7_users(request: Request, raw_data: schemas.PostV7Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v7_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v7/users/user_id/')
async def put_v7_users_user_id(request: Request, raw_data: schemas.PutV7UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v7_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v7/users/user_id/')
async def delete_v7_users_user_id(request: Request, query: schemas.DeleteV7UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v7_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v8/users/user_id/')
async def put_v8_users_user_id(request: Request, raw_data: schemas.PutV8UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v8_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v8/users/user_id/')
async def delete_v8_users_user_id(request: Request, query: schemas.DeleteV8UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v8_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v9/users/user_id/')
async def put_v9_users_user_id(request: Request, raw_data: schemas.PutV9UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v9_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v9/users/user_id/')
async def delete_v9_users_user_id(request: Request, query: schemas.DeleteV9UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v9_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v10/users/')
async def post_v10_users(request: Request, raw_data: schemas.PostV10Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v10_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v10/users/user_id/')
async def put_v10_users_user_id(request: Request, raw_data: schemas.PutV10UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v10_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v10/users/user_id/')
async def delete_v10_users_user_id(request: Request, query: schemas.DeleteV10UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v10_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v11/users/')
async def get_v11_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v11_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v11/users/user_id/')
async def get_v11_users_user_id(request: Request, query: schemas.GetV11UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v11_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v11/users/')
async def post_v11_users(request: Request, raw_data: schemas.PostV11Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v11_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v11/users/user_id/')
async def put_v11_users_user_id(request: Request, raw_data: schemas.PutV11UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v11_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v11/users/user_id/')
async def delete_v11_users_user_id(request: Request, query: schemas.DeleteV11UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v11_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v12/users/')
async def get_v12_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v12_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v12/users/user_id/')
async def get_v12_users_user_id(request: Request, query: schemas.GetV12UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v12_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v12/users/')
async def post_v12_users(request: Request, raw_data: schemas.PostV12Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v12_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v12/users/user_id/')
async def put_v12_users_user_id(request: Request, raw_data: schemas.PutV12UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v12_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v12/users/user_id/')
async def delete_v12_users_user_id(request: Request, query: schemas.DeleteV12UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v12_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v13/users/')
async def get_v13_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v13_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v13/users/user_id/')
async def get_v13_users_user_id(request: Request, query: schemas.GetV13UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v13_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v13/users/')
async def post_v13_users(request: Request, raw_data: schemas.PostV13Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v13_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v13/users/user_id/')
async def put_v13_users_user_id(request: Request, raw_data: schemas.PutV13UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v13_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v13/users/user_id/')
async def delete_v13_users_user_id(request: Request, query: schemas.DeleteV13UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v13_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v14/users/')
async def get_v14_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v14_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/v14/users/user_id/')
async def get_v14_users_user_id(request: Request, query: schemas.GetV14UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_v14_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/v14/users/')
async def post_v14_users(request: Request, raw_data: schemas.PostV14Users, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_v14_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/v14/users/user_id/')
async def put_v14_users_user_id(request: Request, raw_data: schemas.PutV14UsersUserId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_v14_users_user_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/v14/users/user_id/')
async def delete_v14_users_user_id(request: Request, query: schemas.DeleteV14UsersUserIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_v14_users_user_id(request, db, query.user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

