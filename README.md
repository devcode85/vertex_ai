# Video Generator with Google Vertex AI

A Python application that uses Google Vertex AI's Veo 3.0 model to generate high-quality videos from text prompts.

## Features

- Generate 8-second videos in 16:9 aspect ratio
- Uses Google's Veo 3.0 model for video generation
- Automatic video saving to local directory
- Error handling and operation status monitoring

## Prerequisites

- Python 3.8 or higher
- Google Cloud account with Vertex AI API enabled
- Google Cloud credentials properly configured

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd vertex_ai
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
```
Edit the `.env` file with your Google Cloud project details.

## Configuration

Create a `.env` file in the project root with the following variables:

```env
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_GENAI_USE_VERTEXAI=True
```

## Usage

Run the video generation script:

```bash
python generate_video.py
```

The generated video will be saved in the `output_videos/` directory as `generated_video.mp4`.

## Customization

You can modify the video generation parameters in `generate_video.py`:

- `prompt`: Change the text description for your video
- `aspect_ratio`: Adjust video dimensions (e.g., "1:1", "9:16", "16:9")
- `duration_seconds`: Set video length (up to model limits)

## Project Structure

```
vertex_ai/
├── generate_video.py    # Main video generation script
├── requirements.txt     # Python dependencies
├── .env.example        # Environment variables template
├── output_videos/      # Generated videos directory
└── README.md          # This file
```

## Requirements

- `google-cloud-aiplatform>=1.35.0`
- `python-dotenv>=1.0.0`
- `requests>=2.31.0`
- `google-auth>=2.22.0`
- `google-genai>=1.23.0`

## Authentication

This project requires Google Cloud authentication. You can authenticate using:

1. **Service Account Key**: Set the `GOOGLE_APPLICATION_CREDENTIALS` environment variable
2. **gcloud CLI**: Run `gcloud auth application-default login`
3. **Compute Engine**: Automatic authentication when running on GCP

## Error Handling

The script includes comprehensive error handling for:
- Operation failures
- Empty video responses
- Network timeouts
- Authentication issues

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

This project uses Google's Veo 3.0 model which may have usage limits and costs associated. Please check Google Cloud pricing for Vertex AI services.