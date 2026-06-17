from sqlmodel import SQLModel, create_engine, Session ,Field
from datetime import datetime,timedelta
engine = create_engine("sqlite:///short_link.db")
class Link(SQLModel,table=True):
    __tablename__="links"
    id:int = Field(primary_key=True)
    link: str 
    short:str = Field(unique=True)
    created_at:datetime
    expires_at: datetime
    clicks: int = Field(default=0)
SQLModel.metadata.create_all(engine)


# with Session(engine) as session: 
#     l = Link(link = "https://yandex-images.clstorage.net/5CSqm0190/325509X2/3F5BetjbPuVX900goELXqcq6dKlh1kyIVkQpMDi5eJfjvEv2PfX7QYj4wvGnvp3HLkphEgLVRQKqcoe2pZx0kkk6ET6sHwr08qIJcSRWF9la-4AYtVZI-ZNkmEGNqcwXFky7xn4WLFP_qwAykKlqEKpfYZJ3lOGzvrT0d6UIEzEcL5H5iGs_4cRkbtZzQfWYK-rjSiK3ejriFomGjrhOUsTLX7LcdyyizQnysTALu7D5XTFS5IUF0D1nxQEES4Hir2xhCvoLfqCGhbxmclHnudmLcPlTFSjJYaWJZM9b7BP0u8wAL6VM8n1KsmHwenrCCq5w0mSGJfDvtcWSxEhBElzfkZtrSt3zdefMJpDwVNrYuULag9YaKoGV6OW-uy3w1tn8At2Gz3L_OpDwgOg7gSiPkQFUpCcxz5SlkJVLkZL8jmM4iKq8sxWWrtYhU8c6G2hxKQGkqUoCJGslvhtesyWabIA-p75Tj8pQQLIL2hAIvHLTNzf2wh_1FqPWmfBwnCywS9tKP4MXF69moOKnK3gbwXghdZjKsCRr934YjZLWi19xjyW_Ik2aMhCC-nqQOz2g4PaV15DudkcBB7vQEu6NgHvJ60_j9xQvVLEwNZgb-GHYgKcqG8OXOUXdKL4wd9l88e-lHLGM6IJy0LhpARs9E-AFZhQwXvSV09foQBLMPeFZ2WjP4cRXbsRj4mWLe7qBCNHHezijxInEj_t9saTqPiBMhe0SvzqRk8DoaMDZn6DyxdelwnzX5UGEq4CgDA5yC4trnTDVhx93AaJUeUpKslgC1_saIJRL9w2bP9OXm9-wH3W8wVzqsPMQSjijCkwjwWbmdUDvVDTTlOuBgazNUzo6210QhoeMZXFQJXgIySL7UtSb2iN26ARtaT3AlHt_cy8WfBKN2qFDQ0vaIvrOUNDWZdQSb7el8Td7YxMNTaLrSpo9ARVEbgTxIteIi8pg-xHFe2iBFJnHDSo8Y", short = "aaa",created_at=datetime.now())
#     session.add(l)
#     session.commit()

def get_session():
    with Session(engine) as session: 
        yield session
