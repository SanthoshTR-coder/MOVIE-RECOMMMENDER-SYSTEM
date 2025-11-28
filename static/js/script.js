document.addEventListener('DOMContentLoaded', () => {
  // Mouse trail effect
  const colors = ["#38bdf8", "#818cf8", "#c084fc", "#e879f9"];
  
  document.addEventListener("mousemove", (e) => {
    createParticle(e.clientX, e.clientY);
  });

  function createParticle(x, y) {
    const particle = document.createElement("div");
    particle.style.position = "fixed";
    particle.style.left = `${x}px`;
    particle.style.top = `${y}px`;
    particle.style.width = `${Math.random() * 8 + 4}px`;
    particle.style.height = particle.style.width;
    particle.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
    particle.style.borderRadius = "50%";
    particle.style.pointerEvents = "none";
    particle.style.transform = "translate(-50%, -50%)";
    particle.style.zIndex = "9999";
    particle.style.boxShadow = `0 0 10px ${particle.style.backgroundColor}`;
    
    document.body.appendChild(particle);

    const animation = particle.animate(
      [
        { transform: "translate(-50%, -50%) scale(1)", opacity: 1 },
        { transform: `translate(${Math.random() * 40 - 20}px, ${Math.random() * 40 - 20}px) scale(0)`, opacity: 0 }
      ],
      {
        duration: 800,
        easing: "cubic-bezier(0, .9, .57, 1)",
      }
    );

    animation.onfinish = () => particle.remove();
  }
});
