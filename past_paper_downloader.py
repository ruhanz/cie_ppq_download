# import time
#
# import requests
# from bs4 import BeautifulSoup
#
# import pyperclip, re, pyautogui, pickle
#
# def find_exam_series_links(html_text:str,pattern:str) -> list[str]:
#     links = re.findall(pattern, html_text)
#     print(links)
#     return links
#
# def find_pdf_links(text:str) -> list[str]:
#     # pattern = r'https?://[^\s]+\.pdf'
#     qp_pattern = r'https?://[^\s]+/\d{4}_[a-zA-Z]\d{2}_qp_\d{2}\.pdf'
#     ms_pattern = r'https?://[^\s]+/\d{4}_[a-zA-Z]\d{2}_ms_\d{2}\.pdf'
#     qp_pdf_links = re.findall(qp_pattern, text)
#     ms_pdf_links = re.findall(ms_pattern, text)
#     return qp_pdf_links + ms_pdf_links
#
# def download_files(url:str, headers) -> None:
#     response = requests.get(
#         url, headers=headers)
#
#     # Write response content to file
#     pdf_file_name = 'example.pdf'
#     file = open(str(pdf_file_name), 'wb')
#     file.write(response.content)
#     file.close()
#     print("Downloaded file:", pdf_file_name)
#
#
# headers = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; rv:108.0) Gecko/20100101 Firefox/108.0'
# }
#
# # print(len('https://pastpapers.papacambridge.com/'))
#
# def download_cs_9608() -> None:
#     file = open('cs_9608_exam_series_urls.p','rb')
#     exam_series_links = pickle.load(file)
#     file.close()
#
#     pdf_links = []
#     time.sleep(5)
#     for exam_series_link in exam_series_links:
#         print(exam_series_link)
#         pyautogui.hotkey('ctrl','t')
#         pyautogui.typewrite(exam_series_link)
#         pyautogui.press('enter')
#         time.sleep(7)
#         pyautogui.hotkey('ctrl','u')
#         time.sleep(2)
#         pyautogui.hotkey('ctrl','a')
#         pyautogui.hotkey('ctrl','c')
#         pdf_links += find_pdf_links(text=pyperclip.paste())[0]
#         pyautogui.hotkey('ctrl', 'w')
#         pyautogui.hotkey('ctrl', 'w')
#     print('')
#     for link in pdf_links:
#         print(link)
#
#
# def main():
#     download_cs_9608()
# def pickle_urls():
#     time.sleep(5)
#     arr = []
#     for i in range(16):
#         pyautogui.hotkey('alt', 'd')
#         pyautogui.hotkey('ctrl', 'c')
#         arr.append(pyperclip.paste())
#         pyautogui.hotkey('ctrl', 'w')
#     file = open('fm_9231_exam_series_urls.p', 'wb')
#     pickle.dump(arr, file)
#     file.close()
#
#
# if __name__ == '__main__':
#     main()
#
try:
    from bs4 import BeautifulSoup
    import requests
    import PyPDF2
    installed = True
except ModuleNotFoundError or ImportError:
    input('Please install the following packages: bs4, requests, PyPDF2')
    installed = False

import re
import os
import shutil
#
# url = 'https://gceguide.net/papers/A%20Levels/Mathematics%20-%20Further%20(9231)/'
# response = requests.get(url)
#
# soup = BeautifulSoup(response.text, 'html.parser')
# pdf_links = [a['href'] for a in soup.find_all('a', href=True) if re.search(r'\d{4}',a['href'])]
# for a in soup.find_all('a', href=True):
#     print(a['href'])
# print(pdf_links)
# for link in pdf_links[:3]:
#     pdf_url = url + link
#     response = requests.get(pdf_url)
#     with open(link.split('/')[-1], 'wb') as f:
#         f.write(response.content)
#     print(f"Downloaded {link.split('/')[-1]}")

def GCE_guide(choice):
    base_url = input('Enter gceguide url of the subject: ')
    folder_name = input('Enter folder name of the past papers: ')
    years = [int(i) for i in input('Enter years, separated by commas: ').split(',')]
    papers = [int(i) for i in input('Enter papers, separated by commas: ').split(',')]
    order = input("Select order of years ('asc','desc'): ")

    subject = base_url.split('/')[-2].replace('-',' ')
    os.mkdir(os.getcwd() + '\\' + folder_name)
    for i in papers:
        os.mkdir(os.getcwd() + '\\' + folder_name + f'\\P{i}')
    if choice=='qp+ms':
        for year in years:
            url = base_url + str(year) + '/'
            response = requests.get(url)
            # qp_pattern = r'\d{4}_[a-zA-Z]\d{2}_qp_\d{2}\.pdf'
            # ms_pattern = r'\d{4}_[a-zA-Z]\d{2}_ms_\d{2}\.pdf'

            soup = BeautifulSoup(response.text, 'html.parser')
            for paper in papers:
                qp_pattern = f'\\d{{4}}_[a-zA-Z]\\d{{2}}_qp_{paper}\\d\\.pdf'
                ms_pattern = f'\\d{{4}}_[a-zA-Z]\\d{{2}}_ms_{paper}\\d\\.pdf'
                pdf_links = [a['href'] for a in soup.find_all('a', href=True) if
                             (re.search(qp_pattern, a['href']) or re.search(ms_pattern, a['href']))]

            print('')
            print(f'year {year}: ')

            try:
                for link in pdf_links:
                    pdf_url = url + link
                    response = requests.get(pdf_url)
                    pdf_name = link.split('/')[-1]
                    paper = pdf_name[12]
                    pdf_name = pdf_name[:5] + pdf_name[6:8] + pdf_name[5] + pdf_name[8] + pdf_name[12:14] + (
                        '_zs.pdf' if pdf_name[9] == 'm' else '_qp.pdf')
                    with open(os.getcwd() + '\\' + folder_name + f'\\P{paper}\\' + pdf_name, 'wb') as f:
                        f.write(response.content)
                    print(f"Downloaded {link.split('/')[-1]}")
            except FileNotFoundError:
                input('Error. Check if total number of papers was entered correctly. ')
    elif choice=='ms':
        for year in years:
            url = base_url + str(year) + '/'
            response = requests.get(url)
            # qp_pattern = r'\d{4}_[a-zA-Z]\d{2}_qp_\d{2}\.pdf'
            # ms_pattern = r'\d{4}_[a-zA-Z]\d{2}_ms_\d{2}\.pdf'

            soup = BeautifulSoup(response.text, 'html.parser')
            for paper in papers:
                ms_pattern = f'\\d{{4}}_[a-zA-Z]\\d{{2}}_ms_{paper}\\d\\.pdf'
                pdf_links = [a['href'] for a in soup.find_all('a', href=True) if re.search(ms_pattern, a['href'])]

            print('')
            print(f'year {year}: ')

            try:
                for link in pdf_links:
                    pdf_url = url + link
                    response = requests.get(pdf_url)
                    pdf_name = link.split('/')[-1]
                    paper = pdf_name[12]
                    pdf_name = pdf_name[:5] + pdf_name[6:8] + pdf_name[5] + pdf_name[8] + pdf_name[12:14] + (
                        '_zs.pdf' if pdf_name[9] == 'm' else '_qp.pdf')
                    with open(os.getcwd() + '\\' + folder_name + f'\\P{paper}\\' + pdf_name, 'wb') as f:
                        f.write(response.content)
                    print(f"Downloaded {link.split('/')[-1]}")
            except FileNotFoundError:
                input('Error. Check if total number of papers was entered correctly. ')
    elif choice=='qp':
        for year in years:
            url = base_url + str(year) + '/'
            response = requests.get(url)
            # qp_pattern = r'\d{4}_[a-zA-Z]\d{2}_qp_\d{2}\.pdf'
            # ms_pattern = r'\d{4}_[a-zA-Z]\d{2}_ms_\d{2}\.pdf'

            soup = BeautifulSoup(response.text, 'html.parser')
            for paper in papers:
                qp_pattern = f'\\d{{4}}_[a-zA-Z]\\d{{2}}_qp_{paper}\\d\\.pdf'
                pdf_links = [a['href'] for a in soup.find_all('a', href=True) if re.search(qp_pattern, a['href'])]

            print('')
            print(f'year {year}: ')

            try:
                for link in pdf_links:
                    pdf_url = url + link
                    response = requests.get(pdf_url)
                    pdf_name = link.split('/')[-1]
                    paper = pdf_name[12]
                    pdf_name = pdf_name[:5] + pdf_name[6:8] + pdf_name[5] + pdf_name[8] + pdf_name[12:14] + (
                        '_zs.pdf' if pdf_name[9] == 'm' else '_qp.pdf')
                    with open(os.getcwd() + '\\' + folder_name + f'\\P{paper}\\' + pdf_name, 'wb') as f:
                        f.write(response.content)
                    print(f"Downloaded {link.split('/')[-1]}")
            except FileNotFoundError:
                input('Error. Check if total number of papers was entered correctly. ')

    # merging pdfs



    def merge_pdfs(pdf_list, output):
        pdf_writer = PyPDF2.PdfWriter()

        for pdf in pdf_list:
            pdf_reader = PyPDF2.PdfReader(pdf)
            for page in range(len(pdf_reader.pages)):
                pdf_writer.add_page(pdf_reader.pages[page])

        with open(output, 'wb') as out:
            pdf_writer.write(out)

    for i in papers:
        folder_path = os.getcwd() + '\\' + folder_name + f'\\P{i}'
        pdf_files = sorted([os.path.join(folder_path, f) for f in os.listdir(folder_path) if f.endswith('.pdf')], reverse = (order == 'desc'))
        output_file = os.getcwd() + '\\' + folder_name + '\\' + f'{subject} P{i} {'ms' if choice == 'ms' else ('qp' if choice == 'qp' else '')} {years[0]}-{years[-1]}.pdf'
        if pdf_files:
            merge_pdfs(pdf_files, output_file)
            print(f'Merged {len(pdf_files)} PDFs into {output_file}')
        else:
            print('No PDF files found in the specified folder.')

def best_exam_help(choice, subject_id, years, paper, order, folder_name):
    def pdf_name(link):
        orig_name = link.split('/')[-1]
        new_name = orig_name[:5] + orig_name[6:8] + orig_name[5] + orig_name[8] + orig_name[12:14] + (
            '_ms.pdf' if orig_name[9] == 'm' else '_qp.pdf')
        return new_name

    def delete_downloads():
        folder_path = os.getcwd() + '\\papers to be merged'

        # Delete all files (but keep the directory)
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)
            os.unlink(file_path)
    url = 'https://bestexamhelp.com/exam/cambridge-international-a-level/chemistry-9701/2024/9701_s24_qp_41.pdf'
    #
    # pdf_url = url  # Replace with the actual PDF URL
    # output_path = "downloaded_file.pdf"  # Local filename to save
    #
    # # Send HTTP GET request
    # response = requests.get(pdf_url)
    #
    # Check if request succeeded (status code 200)
    # if response.status_code == 200:
    #     with open(output_path, "wb") as f:
    #         f.write(response.content)  # Save PDF to disk
    #     print(f"PDF saved to {output_path}")
    # else:
    #     print(f"Failed to download. Status code: {response.status_code}")
    subject_dic = {0:'chemistry-9701/',
                   1:'physics-9702/',
                   2: 'mathematics-9709/',
                   3: 'mathematics-further-9231/'}
    subject = subject_dic[subject_id]
    base_url = 'https://bestexamhelp.com/exam/cambridge-international-a-level/' + subject

    if choice=='qp+ms':
        for year in years:
            print(year)
            url = base_url + str(year) + '/'
            pdf_links = ([f'{url}{subject[-5:-1]}_s{str(year)[-2:]}_qp_{paper}{i}.pdf' for i in range(1,4)]+
                         [f'{url}{subject[-5:-1]}_w{str(year)[-2:]}_qp_{paper}{i}.pdf' for i in range(1,4)]+
                         [f'{url}{subject[-5:-1]}_m{str(year)[-2:]}_qp_{paper}{2}.pdf']+
                         [f'{url}{subject[-5:-1]}_s{str(year)[-2:]}_ms_{paper}{i}.pdf' for i in range(1,4)]+
                         [f'{url}{subject[-5:-1]}_w{str(year)[-2:]}_ms_{paper}{i}.pdf' for i in range(1,4)]+
                         [f'{url}{subject[-5:-1]}_m{str(year)[-2:]}_ms_{paper}{2}.pdf'])
            print(pdf_links)
            for link in pdf_links:
                try:
                    print(link)
                    response = requests.get(link)
                    if response.status_code == 200:
                        with open(os.getcwd() + f'\\{folder_name}\\'+pdf_name(link), "wb") as f:
                            f.write(response.content)  # Save PDF to disk
                        print(link.split('/')[-1])
                    else:
                        print(response.status_code)
                        print(12[0])
                except FileNotFoundError:
                    print(link)
                # qp_pattern = r'\d{4}_[a-zA-Z]\d{2}_qp_\d{2}\.pdf'
                # ms_pattern = r'\d{4}_[a-zA-Z]\d{2}_ms_\d{2}\.pdf'




    def merge_pdfs(pdf_list, output):
        pdf_writer = PyPDF2.PdfWriter()

        for pdf in pdf_list:
            pdf_reader = PyPDF2.PdfReader(pdf)
            for page in range(len(pdf_reader.pages)):
                pdf_writer.add_page(pdf_reader.pages[page])

        with open(output, 'wb') as out:
            pdf_writer.write(out)


    # folder_path = os.getcwd() + '\\' + folder_name
    # pdf_files = sorted([os.path.join(folder_path, f) for f in os.listdir(folder_path) if f.endswith('.pdf')], reverse = (order == 'desc'))
    # output_file = os.getcwd() + f'{subject[:-2]} P{paper} {'ms' if choice == 'ms' else ('qp' if choice == 'qp' else '')} {years[0]}-{years[-1]}.pdf'
    # if pdf_files:
    #     merge_pdfs(pdf_files, output_file)
    #     print(f'Merged {len(pdf_files)} PDFs into {output_file}')
    # else:
    #     print('No PDF files found in the specified folder.')
    # delete_downloads()

if __name__ == '__main__':
    # xtreme_papers()
    if installed:
        # GCE_guide(input("Enter choice ('qp', 'ms', 'qp+ms'): "))

        # print('Select subject: '
        #       "0:'chemistry-9701'"
        #       "1:'physics-9702/',"
        #       "2: 'mathematics-9709/',"
        #       "3: 'mathematics-further-9231/'")
        # subject_id = int(input())
        # folder_name = 'papers to be merged'
        # years = [int(i) for i in input('Enter years, separated by commas: ').split(',')]
        # paper = int(input('Enter paper: '))
        # order = input("Select order of years ('asc','desc'): ")
        choice = 'qp+ms'
        years_1 = [i for i in range(2016,2020)]
        years_2 = [i for i in range(2020,2025)]
        order = 'desc'
        os.mkdir(os.getcwd() + '\\physics p4 1')
        os.mkdir(os.getcwd() + '\\physics p4 2')
        os.mkdir(os.getcwd() + '\\physics p5 1')
        os.mkdir(os.getcwd() + '\\physics p5 2')
        os.mkdir(os.getcwd() + '\\chem p5 1')
        os.mkdir(os.getcwd() + '\\chem p5 2')
        best_exam_help(choice,0,years_1,5,order,'chem p5 1')
        best_exam_help(choice,0,years_2,5,order,'chem p5 2')
        best_exam_help(choice,1,years_1,4,order,'physics p4 1')
        best_exam_help(choice,1,years_2,4,order,'physics p4 2')
        best_exam_help(choice,1,years_1,5,order,'physics p5 1')
        best_exam_help(choice,1,years_2,5,order,'physics p5 2')
