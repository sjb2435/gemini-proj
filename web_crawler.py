import sys
import requests
from bs4 import BeautifulSoup

def simple_web_crawler(url):
    """
    주어진 URL에서 웹 페이지를 크롤링하여 제목과 모든 링크를 추출합니다.

    Args:
        url (str): 크롤링할 웹 페이지의 URL.

    Returns:
        None
    """
    print(f"'{url}' 페이지 크롤링을 시작합니다...\n")

    try:
        # 웹 페이지에 GET 요청을 보냅니다.
        response = requests.get(url)
        # 요청이 성공했는지 확인합니다. (HTTP 상태 코드 200)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"웹 페이지를 가져오는 중 오류가 발생했습니다: {e}")
        return

    # 응답 내용을 BeautifulSoup 객체로 파싱합니다.
    soup = BeautifulSoup(response.text, 'html.parser')

    # 페이지 제목 추출
    title = soup.title.string if soup.title else "제목 없음"
    print(f"페이지 제목: {title}\n")

    # 모든 링크 추출
    print("페이지 내 모든 링크:")
    links = soup.find_all('a', href=True)
    if not links:
        print("  링크가 없습니다.")
    for i, link in enumerate(links[:10]): # 최대 10개의 링크만 보여줍니다.
        href = link['href']
        text = link.get_text(strip=True)
        print(f"  {i+1}. 텍스트: '{text}', URL: '{href}'")
    if len(links) > 10:
        print(f"  ...외 {len(links) - 10}개의 링크 더보기.")

    print(f"\n'{url}' 크롤링 완료.")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_url = sys.argv[1]
    else:
        print("사용법: python web_crawler.py <URL>")
        print("기본 URL인 'https://www.naver.com'으로 크롤링을 시작합니다.")
        target_url = "https://www.naver.com" # 또는 "http://quotes.toscrape.com/" 등
    simple_web_crawler(target_url)

