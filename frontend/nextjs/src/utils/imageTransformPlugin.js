// imageTransformPlugin.js
export default function imageTransformPlugin() {
  return {
    name: 'image-transform',
    transform(code) {
      // Add more patterns to catch different image path formats
      // Image paths remain relative - no transformation needed
      return code;
    }
  };
}