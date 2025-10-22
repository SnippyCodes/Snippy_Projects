import { useCallback, useEffect, useRef, useState } from 'react';

function useObjectUrls(images) {
  useEffect(() => {
    return () => {
      images.forEach((img) => URL.revokeObjectURL(img.src));
    };
  }, [images]);
}

export default function Gallery() {
  const [images, setImages] = useState(() => [
    {
      id: 'seed-1',
      src:
        'https://images.unsplash.com/photo-1526406915894-6c0d49b43e53?q=80&w=1200&auto=format&fit=crop',
      alt: 'Abstract metal texture 1',
    },
    {
      id: 'seed-2',
      src:
        'https://images.unsplash.com/photo-1549488497-94d8b1b55b05?q=80&w=1200&auto=format&fit=crop',
      alt: 'Abstract metal texture 2',
    },
    {
      id: 'seed-3',
      src:
        'https://images.unsplash.com/photo-1518779578993-ec3579fee39f?q=80&w=1200&auto=format&fit=crop',
      alt: 'Abstract metal texture 3',
    },
  ]);

  const [viewer, setViewer] = useState(null); // {index}
  const fileInputRef = useRef(null);
  useObjectUrls(images.filter((i) => i.src.startsWith('blob:')));

  const onAddImages = useCallback((evt) => {
    const files = Array.from(evt.target.files || []);
    if (files.length === 0) return;

    const newImages = files.map((file) => ({
      id: `${file.name}-${file.lastModified}-${Math.random().toString(36).slice(2)}`,
      src: URL.createObjectURL(file),
      alt: file.name,
    }));

    setImages((prev) => [...prev, ...newImages]);
    // reset input so the same file can be chosen again later
    evt.target.value = '';
  }, []);

  return (
    <section className="widget-card">
      <div className="widget-header">
        <h3 className="widget-title">Gallery</h3>
        <div className="widget-actions">
          <button
            type="button"
            className="btn btn--primary"
            onClick={() => fileInputRef.current?.click()}
          >
            + Add Image
          </button>
          <input
            ref={fileInputRef}
            type="file"
            accept="image/*"
            multiple
            className="sr-only"
            onChange={onAddImages}
          />
        </div>
      </div>

      <div className="gallery-grid">
        {images.map((img, index) => (
          <button
            key={img.id}
            type="button"
            className="gallery-item"
            onClick={() => setViewer({ index })}
            aria-label={`Open image ${index + 1}`}
          >
            <img src={img.src} alt={img.alt} />
          </button>
        ))}
      </div>

      {viewer && (
        <div className="lightbox" role="dialog" aria-modal="true">
          <button className="lightbox-backdrop" onClick={() => setViewer(null)} />
          <div className="lightbox-body">
            <img
              src={images[viewer.index].src}
              alt={images[viewer.index].alt}
              className="lightbox-image"
            />
            <button
              className="btn btn--ghost lightbox-close"
              onClick={() => setViewer(null)}
              aria-label="Close viewer"
            >
              ✕
            </button>
          </div>
        </div>
      )}
    </section>
  );
}
