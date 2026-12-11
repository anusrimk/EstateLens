import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(page_title='EstateLens | Property valuation', page_icon='🏡', layout='wide')
st.markdown('''<style>
.stApp {background:#f5f4ee;color:#203b32;}
[data-testid="stHeader"] {background:transparent;}
.block-container {max-width:1200px;padding-top:2.5rem;padding-bottom:3rem;}
.stApp h1,.stApp h2,.stApp h3 {color:#203b32;letter-spacing:-.035em;}
.stApp p,.stApp label,.stApp [data-testid="stMarkdownContainer"] {color:#344b42;}
.hero {background:#173d32;border-radius:24px;padding:38px 42px;margin-bottom:28px;color:#fff;}
.hero h1 {color:#fff!important;font-size:clamp(32px,5vw,54px);margin:10px 0;line-height:1.1;}
.hero p {color:#d5e5db!important;max-width:680px;font-size:17px;}
.eyebrow {font-size:12px;letter-spacing:.18em;font-weight:700;color:#b9d3bd;}
[data-testid="stVerticalBlockBorderWrapper"] {background:#fff;border-radius:18px!important;border-color:#dce3da!important;}
[data-baseweb="input"], [data-baseweb="select"] > div {background:#f5f6f1!important;color:#203b32!important;border-color:#dce3da!important;}
[data-baseweb="input"] input,[data-baseweb="select"] span {color:#203b32!important;}
.stNumberInput button {background:#e7ece4!important;color:#203b32!important;}
.stButton button,.stFormSubmitButton button {background:#245641!important;color:white!important;border:0;border-radius:10px;min-height:48px;font-weight:600;}
.result {background:#173d32;border-radius:20px;padding:28px;color:white;margin:12px 0;}
.result p {color:#d5e5db!important;margin:0;}
.result .amount {font-size:clamp(30px,4vw,48px);font-weight:700;letter-spacing:-.04em;margin:8px 0 22px;}
.range-track {height:8px;border-radius:10px;background:#6f9c7d;position:relative;margin:18px 0 10px;}
.range-track:after {content:'';position:absolute;left:var(--marker,50%);top:-5px;width:18px;height:18px;border-radius:50%;background:#fff;transform:translateX(-50%);}
.range-labels {display:flex;justify-content:space-between;font-size:14px;gap:10px;}
</style>''', unsafe_allow_html=True)

MODEL = Path(__file__).resolve().parent / 'outputs' / 'model.joblib'
@st.cache_resource
def load_model():
    return joblib.load(MODEL)

st.markdown('''<div class="hero"><div class="eyebrow">ESTATELENS &nbsp; / &nbsp; PROPERTY INTELLIGENCE</div><h1>Know what your<br>home is worth.</h1><p>Explore a data-driven estimate of a property's value, with a transparent price range and the details that matter.</p></div>''', unsafe_allow_html=True)
if not MODEL.exists():
    st.error('Run 02_Model_Building.ipynb first to generate the trained model.'); st.stop()
b = load_model()
labels = {'OverallQual':'Overall construction & finish quality','OverallCond':'Overall property condition','GrLivArea':'Above-ground living area (sq. ft.)','GarageCars':'Garage capacity (cars)','LotArea':'Total plot area (sq. ft.)','Neighborhood':'Neighbourhood','HouseStyle':'House architectural style','ExterQual':'Exterior material quality','KitchenQual':'Kitchen quality','CentralAir':'Central air conditioning','HouseAge':'Age of the house (years)','TotalSF':'Total floor area including basement (sq. ft.)','TotalBathrooms':'Total bathrooms (full + half)','RemodAge':'Years since last renovation','Fireplaces':'Number of fireplaces'}
quality = {'Ex':'Excellent','Gd':'Good','TA':'Average / typical','Fa':'Fair','Po':'Poor'}
choices = {'ExterQual':quality,'KitchenQual':quality,'CentralAir':{'Y':'Yes','N':'No'},'HouseStyle':{'1Story':'Single-storey house','1.5Fin':'One and a half storeys — finished upper level','1.5Unf':'One and a half storeys — unfinished upper level','2Story':'Two-storey house','2.5Fin':'Two and a half storeys — finished upper level','2.5Unf':'Two and a half storeys — unfinished upper level','SFoyer':'Split foyer','SLvl':'Split level'},'Neighborhood':{'Blmngtn':'Bloomington Heights','Blueste':'Bluestem','BrDale':'Briardale','BrkSide':'Brookside','ClearCr':'Clear Creek','CollgCr':'College Creek','Crawfor':'Crawford','Edwards':'Edwards','Gilbert':'Gilbert','IDOTRR':'Iowa DOT and Railroad','MeadowV':'Meadow Village','Mitchel':'Mitchell','NAmes':'North Ames','NoRidge':'Northridge','NPkVill':'Northpark Villa','NridgHt':'Northridge Heights','NWAmes':'Northwest Ames','OldTown':'Old Town','SWISU':'South & West of Iowa State University','Sawyer':'Sawyer','SawyerW':'Sawyer West','Somerst':'Somerset','StoneBr':'Stone Brook','Timber':'Timberland','Veenker':'Veenker'}}
help_text={'TotalSF':'Basement area + first-floor area + second-floor area.','GrLivArea':'Finished living space above ground; excludes basement.','TotalBathrooms':'Count each full bathroom as 1 and each half bathroom as 0.5, including basement bathrooms.','RemodAge':'Use house age if the property has never been renovated.','OverallQual':'1 = very poor; 10 = excellent.','OverallCond':'1 = very poor; 10 = excellent.'}
values={}
def field(c):
    v=b['defaults'][c]; label=labels.get(c,c)
    if c in b['categories']:
        options=list(b['categories'][c]); mapping=choices.get(c,{})
        values[c]=st.selectbox(label,options,index=options.index(v),format_func=lambda x:mapping.get(x,str(x)),key=c,help=help_text.get(c))
    elif c in ('OverallQual','OverallCond'):
        values[c]=st.slider(label,1,10,int(v),key=c,help=help_text.get(c))
    else:
        step=.5 if c=='TotalBathrooms' else (50. if c in ('GrLivArea','TotalSF','LotArea') else 1.)
        values[c]=st.number_input(label,min_value=0.,value=float(v),step=step,key=c,help=help_text.get(c))

groups=[('01  Location & layout',['Neighborhood','HouseStyle','LotArea','GrLivArea','TotalSF']),('02  Quality & condition',['OverallQual','OverallCond','ExterQual','KitchenQual','HouseAge','RemodAge']),('03  Amenities',['GarageCars','TotalBathrooms','Fireplaces','CentralAir'])]
left,right=st.columns([1.65,1],gap='large')
with left:
    st.subheader('Property profile')
    st.caption('Enter the details of the home you want to evaluate.')
    with st.form('valuation'):
        for title,fields in groups:
            with st.container(border=True):
                st.markdown('### '+title)
                cols=st.columns(2)
                for i,c in enumerate(fields):
                    with cols[i%2]: field(c)
        submitted=st.form_submit_button('Calculate property valuation',use_container_width=True)
    if submitted:
        if values['RemodAge']>values['HouseAge'] or values['TotalSF']<values['GrLivArea']:
            st.warning('Check your inputs: renovation age should not exceed house age, and total floor area should include above-ground living area.')
        else:
            row=pd.DataFrame([values],columns=list(b['defaults']))
            price=max(0,float(b['model'].predict(row)[0])); r=float(b['radius'])
            st.session_state['valuation_result']=(price,max(0,price-r),price+r)
with right:
    st.subheader('Your valuation')
    st.caption('Estimated sale price · USD')
    if 'valuation_result' in st.session_state:
        price,low,high=st.session_state['valuation_result']; marker=100*(price-low)/max(high-low,1)
        st.markdown(f'''<div class="result"><p>ESTIMATED PROPERTY VALUE</p><div class="amount">${price:,.0f}</div><p>Estimated selling range</p><div class="range-track" style="--marker:{marker:.2f}%"></div><div class="range-labels"><span>${low:,.0f}</span><span>${high:,.0f}</span></div></div>''',unsafe_allow_html=True)
        st.caption('Based on the last submitted property profile. Nominal 90% marginal prediction interval; individual coverage is not guaranteed.')
    else:
        st.markdown('<div class="result"><p>ESTIMATED PROPERTY VALUE</p><div class="amount">—</div><p>Complete the property profile and calculate your valuation to see the estimated price and range.</p></div>',unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown('### About this estimate')
        st.write('The model uses property size, location, condition and amenities to estimate historical sale prices.')
        st.markdown('**Market:** Ames, Iowa, USA')
        st.markdown('**Dataset:** Ames Housing')
        st.markdown('**Currency:** US dollars (USD)')
    with st.container(border=True):
        st.markdown('### Understanding uncertainty')
        st.write('Luxury and unusual properties may have larger prediction errors. This tool is an academic demonstration, not a current market appraisal.')
st.divider()
st.caption('EstateLens · Machine learning for transparent property valuation · Academic project')
