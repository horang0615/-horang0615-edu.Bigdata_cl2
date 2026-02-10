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
      print("[%s] URL Request Success" % datetime.datetime.now()) 
      return response.read().decode('utf-8')
  
  except Exception as e:
    print(e)
    print("[%s] Error for URL : %s" % (datetime.datetime.now(), url))
  return None

def getNaverSearch(node, srcText, start, display):
  base ='https://openapi.naver.com/v1/search'
  node = "/%s.json" % node 
  parameters = "?query=%s&start=%s&display=%s" %(urllib.parse.quote(srcText),start,display)
  url = base + node + parameters
  responseDecode = getRequestUrl(url) 

  if (responseDecode == None):
    return None
  else:
    return json.loads(responseDecode)
  
  #블로그 응답필드
def getPostData_blog(post, jsonResult, cnt):
  title = post['title']
  description = post['description']
  link = post['link']
  bloggername = post['bloggername']
  bloggerlink = post['bloggerlink']
 
  pDate = post.get('postdate') 
  try:
      pDate = datetime.datetime.strptime(pDate, '%Y%m%d').strftime('%Y-%m-%d')
  except Exception:
      pDate = pDate or datetime.datetime.now().strftime('%Y-%m-%d') 
 
  jsonResult.append({
          'cnt': cnt, 
          'title': title, 
          'description' : description, 
          'link' : link,
          'bloggername': bloggername, 
          'pDate': pDate
  })
  return

def main():
  node = 'blog' 
  srcText = input('검색어를 입력하세요: ')
  cnt = 0 
  jsonResult = [] 

  jsonResponse = getNaverSearch(node, srcText, 1, 100) # 겟네이버 함수 만들었어 위에도 만드니까 오류안나 1부터 100까지 검색해달라
  total= jsonResponse['total']

  while((jsonResponse!= None) and (jsonResponse['display'] !=0)):
    for post in jsonResponse['items']:
      cnt += 1 
      getPostData_blog(post, jsonResult, cnt)

    start = jsonResponse['start'] + jsonResponse['display'] 
    if start == 1001: break 
    jsonResponse = getNaverSearch(node, srcText, start, 100)

  print('전체검색 : %d 건' % total)

  with open('%s_naver_%s.json' % (srcText, node),'w', encoding='utf8')  as outfile: 
    jsonFile = json.dumps(jsonResult, indent=4, sort_keys=True, ensure_ascii=False)
    outfile.write(jsonFile)

  print("가져온 데이터 : %d 건" %(cnt))


  #print(total)
  #print(jsonResponse)

if __name__ =='__main__':
  main()
