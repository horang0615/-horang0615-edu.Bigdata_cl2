import urllib.request
import urllib.parse
import datetime
import json

client_id = 'PzotMmqScMqWw97reQnt'
client_secret = '3HhjLzfnvG'
def getRequestUrl(url):
  req = urllib.request.Request(url)
  req.add_header("X-Naver-Client-ID", client_id)
  req.add_header("X-Naver-Client-Secret", client_secret)
  
  try: 
    response = urllib.request.urlopen(req)
    if response.getcode() == 200:
      print("[%s] URL Request Success" % datetime.datetime.now()) #현재시간
      return response.read().decode('utf-8')
  
  except Exception as e:
    print(e)
    print("[%s] Error for URL : %s" % (datetime.datetime.now(), url))
  return None


#네이버 API에 약속된 양식이 있어.책 132에도 있어~~
def getNaverSearch(node, srcText, start, display):
  base ='https://openapi.naver.com/v1/search'
  node = "/%s.json" % node # 아래 blog.json 형태로 간다. 
  parameters = "?query=%s&start=%s&display=%s" %(urllib.parse.quote(srcText),start,display)
  #ul한글 파싱함
  url = base + node + parameters

  responseDecode = getRequestUrl(url) #url을 re~로 데이터를 받았어 없을수도 있으니-
  if (responseDecode == None):
    return None
  else:
    #json 문자열을 파이썬 객체로 변환하기 위해 사용 : loads()
    return json.loads(responseDecode)
  
def getPostData_blog(post, jsonResult, cnt):
  # 블로그 응답필드
  title = post['title']
  description = post['description']
  link = post['link']
  bloggername = post['bloggername']
  bloggerlink = post['bloggerlink']
 
  # strptime : 날짜와 시간 형식의 문자열을 datetime으로 변환
  pDate = post.get('postdate') 
  try:
      pDate = datetime.datetime.strptime(pDate, '%Y%m%d').strftime('%Y-%m-%d')
  except Exception:
      # 빈값/이상값이면 원문 그대로 두거나 오늘 날짜로 대체
      pDate = pDate or datetime.datetime.now().strftime('%Y-%m-%d') 


  # strftime : 날자와 시간(datetime)을 문자열로 출력
  jsonResult.append({
          'cnt': cnt, 
          'title': title, 
          'description' : description, 
          'link' : link,
          'bloggername': bloggername, 
          'pDate': pDate
  }) #딕셔너리로 받아 파이썬과 호환을 위해
  return

def main():
  node = 'blog' #네이버 뉴스텝에서 원하는거 찾을려고 뉴스잡아
  srcText = input('검색어를 입력하세요: ')
  cnt = 0 #몇개 검색하는지 궁금해
  jsonResult = [] #제이슨으로 담아

  jsonResponse = getNaverSearch(node, srcText, 1, 100) # 겟네이버 함수 만들었어 위에도 만드니까 오류안나 1부터 100까지 검색해달라
  total= jsonResponse['total']

  while((jsonResponse!= None) and (jsonResponse['display'] !=0)):
    for post in jsonResponse['items']:
      cnt += 1 #게시글 하나 증가시켜라
      getPostData_blog(post, jsonResult, cnt)

    start = jsonResponse['start'] + jsonResponse['display'] # 100씩 for문 돌려
    if start == 1001: break #네이버 뉴스는 1000개가지 무료제공
    jsonResponse = getNaverSearch(node, srcText, start, 100)

  print('전체검색 : %d 건' % total)
  # dumps() :파이썬 객체를 json 문자열로 변환
  with open('%s_naver_%s.json' % (srcText, node),'w', encoding='utf8')  as outfile: 
    jsonFile = json.dumps(jsonResult, indent=4, sort_keys=True, ensure_ascii=False)
    outfile.write(jsonFile)

  print("가져온 데이터 : %d 건" %(cnt))


  #print(total)
  #print(jsonResponse)

if __name__ =='__main__':
  main()