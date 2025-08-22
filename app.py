from flask import Flask, render_template, request, send_file, redirect, url_for, flash
import yt_dlp
import os
import uuid

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # Needed for flashing messages
DOWNLOAD_FOLDER = 'downloads'

if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download():
    video_url = request.form.get('url')

    if not video_url:
        flash("Please enter a valid URL.")
        return redirect(url_for('index'))

    filename = str(uuid.uuid4()) + '.mp4'
    output_path = os.path.join(DOWNLOAD_FOLDER, filename)

    ydl_opts = {
        'format': 'best',
        'outtmpl': output_path,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])
        return send_file(output_path, as_attachment=True)
    except Exception as e:
        flash("Error downloading video: {}".format(str(e)))

        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
