# -------------------------------------------
# Project: concaシリアルコード用QRコードの自動生成
# Author: Jolon
# Usage: python genereate_qrcode.py --code [CSV file of serial codes] --outdir [output directory path] --ncol [number of columns of QR matrix]
# -------------------------------------------

#モジュール
import sys
import os
import glob
import argparse
import pandas as pd
import qrcode
import qr
from PIL import Image, ImageDraw, ImageFont


#引数のパース
def arg_parser():
  args = sys.argv
  parser = argparse.ArgumentParser()
  parser.add_argument('--code', help='Serial code', default='example.csv')
  parser.add_argument('--outdir', help='Output directory', default='.')
  parser.add_argument('--ncol', help='Number of columns of QR matrix', default=5)

  return parser.parse_args()


def generate_qrcodes(codes_list, out_dir):
  #出力ディレクトリの作成
  if not os.path.exists(out_dir):
    os.makedirs(out_dir)

  #QRコード生成
  for i in range(len(codes_list)):    
    #QRコード化したい文字列を指定
    QR_STR = codes_list[i]

    #QRコード画像ファイル名
    QR_FILE_NAME = out_dir + '/QR_' + QR_STR + '.png'

    #QRコードの設定
    qr = qrcode.QRCode(
      version=2, #QRコードのバージョン(1~40)
      error_correction=qrcode.constants.ERROR_CORRECT_H #誤り訂正レベル(L：約7%,M：約15%,Q:約25%,H:約30%)
    )

    #QRコード化したい文字列を追加
    qr.add_data(QR_STR)

    #QRコード作成
    qr.make()

    #QRコードの画像化
    img = qr.make_image()

    #QRコード下にシリアルコードを追記 (位置調整必要)
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype('Menlo.ttc', 30)
    draw.text((47.5, 295), QR_STR, font=font)

    #画像ファイルを保存
    img.save(QR_FILE_NAME)


def get_concat_v(img1, img2):
  dst = Image.new('RGB', (img1.width, img1.height + img2.height))
  dst.paste(img1, (0, 0))
  dst.paste(img2, (0, img1.height))
  return dst


def get_concat_h(img_files):
  img1 = Image.open(img_files[0])
  img2 = Image.open(img_files[1])
  dst_h_in = Image.new('RGB', (img1.width + img2.width, img1.height))
  dst_h_in.paste(img1, (0, 0))
  dst_h_in.paste(img2, (img1.width, 0))
  
  for i in range(2, len(img_files)):
    im_i = Image.open(img_files[i])
    dst_h_out = Image.new('RGB', (dst_h_in.width + im_i.width, dst_h_in.height))
    dst_h_out.paste(dst_h_in, (0, 0))
    dst_h_out.paste(im_i, (dst_h_in.width, 0))
    dst_h_in = dst_h_out
    
  return dst_h_out


def concat_qrcodes(out_dir, ncol):
  qrcode_files = glob.glob(out_dir + '/*')
  qrcode_files = [s for s in qrcode_files if 'QR_' in s]
  qrcode_files.sort()
    
  img_files = qrcode_files[0: ncol]
  dst_h_1 = get_concat_h(img_files)
  for i in range(ncol, len(qrcode_files), ncol):
    img_files = qrcode_files[i: i+ncol]
    dst_h_2 = get_concat_h(img_files)
    dst_v = get_concat_v(dst_h_1, dst_h_2)
    dst_h_1 = dst_v

  return dst_v


def main():
  #引数の取得
  args = arg_parser()
  codes = args.code
  out_dir = args.outdir
  ncol = int(args.ncol)
  codes_df = pd.read_csv(codes)
  codes_list = list(codes_df.iloc[:,0])

  generate_qrcodes(codes_list, out_dir)
  concat_qrcodes(out_dir, ncol=ncol).save(out_dir + '/MatrixQR.png')

  print('QR Codes genereated!\nCheck the images: ' + out_dir + '/')


if __name__ == "__main__":
  main()

