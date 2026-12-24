# Twin-Post Frame

The two fixed members that hold a pair of parallel posts standing, generated
with **CadQuery** (B-Rep): a floor base with a socket for each post, and a
crossbar that ties their tops. With two posts they make a freestanding portal.

Part of the **Yantra4D Hyperobjects Commons**. Official visualizer and
configurator: [Yantra4D](https://app.yantra4d.com).

## What the two numbers decide

Everything in this family follows from the **post section** (`post_w` ×
`post_d`) and the **spacing** between the two post axes. Set them once and the
base and the crossbar agree: the sockets in the base and the caps under the
crossbar sit on the same two points, and a post cut square at both ends closes
the rectangle.

The posts are not part of this cartridge. Any rectangular tube or bar of the
declared section fits; a column with index holes turns the portal into a
height-adjustable rack.

Where the posts stand along the base (`post_y`) decides which way the frame
resists tipping. A base that reaches forward of the posts carries a load hung
in front of them; one that reaches both ways stands under a load on either
side. The manifest warns when the posts sit within a fifth of the depth from
an edge.

## Solid or hollow, and two optional members

- **`tube_t`** makes the members hollow, as if welded from rectangular tube
  with that wall. In both bases one connected bore runs through the rails and
  the cross members and comes out at the rear end of each rail; the front ends
  are closed. The ledge stays solid. The crossbar's bore is open at both ends.
  At 0, the default, everything is solid. A socket or a cap is then a shallow
  locating step in the wall: it has to be 2 mm shallower than `tube_t`, and the
  bolt on the post axis passes through both walls. The foot holes move in a
  little when they would otherwise touch the closed front end
  (`tube_t + foot_bolt_d / 2 + 1` from the edge, or their usual place if that
  is further in).
- **`collar_h`** and **`collar_t`** raise a collar round each post on top of
  its rail. Inside, it continues the socket: the post plus `fit` on each side.
  It braces the post over its height, which a shallow socket cannot. With
  `socket_depth` 0 there is no pocket at all: the post stands on the full wall of
  the rail and the collar alone holds it.
- **`collar_screw_d`** puts eight holes in each collar, for screws that press the
  post against the opposite wall and take out the `fit`, so it cannot rock. Each
  wall has two, a quarter of the post either side of its axis: near the top in
  the rear and the outboard walls, near the foot in the front and the inboard
  ones. So the post is held at two heights in both directions.
- **`mid_member`** joins the rails with a third cross member of depth `mid_d`,
  as high as the rails, centred on `mid_y`. That line is measured from the line
  of the posts, so 0 puts the member between them.
- **`rear_gap`** splits the rear member into two, with an open slot of that width
  between them from rail to rail, midway in `rear_d`: for a belt, a strap or cables
  that go down behind the posts, or a plate that hangs between the two. Each is then
  `(rear_d - rear_gap) / 2` deep. Hollow, each is a tube of its own with a full wall on
  both sides of the slot, and its bore joins those of the rails like the others. The
  rear seats keep their place, with two of their four holes on each member.
- **`bolt_access_d`** opens the top wall of a hollow crossbar over each post bolt, so
  that a socket wrench reaches the nut or the head, which then clamps the lower
  wall alone and does not squeeze the tube. It does nothing on a solid crossbar.

## Modes

| Mode | Part | Description |
| :--- | :--- | :--- |
| **Base** | `base` | Two rails joined by a rear and a front member, open in the middle. Each rail has a socket the post stands in, a bolt hole up through the socket floor, and a hole near each end for the stud of a levelling foot. |
| **Base with Front Ledge** | `base_ledged` | The same base with a low ledge along its front, below the top of the rails, for what must stand lower than the base and just in front of it: the hinge blocks of a folding platform, a kick plate. Two seats on the ledge, each a pair of holes, sit symmetric about the centre. |
| **Crossbar** | `crossbar` | A bar across the two post tops with a bolt hole down into each. With `cap_depth` above 0 a pocket caps each post; at 0 the underside is flat. With `arm_mount` on, two blind holes in the front face take the bolts of a hanging accessory. |

## Parameters

| Parameter | Range | Meaning |
| :--- | :--- | :--- |
| `spacing` | 200–1500 mm | Distance between the two post axes |
| `post_w`, `post_d` | 20–120 mm | Post section: width along the line between the posts, and depth |
| `fit` | 0.2–2 mm | Clearance per side between a post and its socket or cap |
| `bolt_d` | 4.5–12.5 mm | Clearance hole on each post axis |
| `base_depth`, `post_y` | 200–1000 mm, 40–800 mm | Length of the rails, and distance from the rear edge to the post axis |
| `rail_margin`, `rail_h` | 8–60 mm, 20–120 mm | How much wider than the post each rail is per side, and the height of the base |
| `rear_d`, `front_d` | 40–300 mm | Depth of the rear and the front member |
| `socket_depth` | 0–40 mm | How deep each post sits in the base; 0 leaves the rail flat |
| `foot_bolt_d` | 4.5–12.5 mm | Hole for each levelling-foot stud |
| `bar_h`, `bar_margin`, `cap_depth` | 15–120 mm, 0–20 mm, 0–30 mm | Crossbar height, its margin round the post section, and the depth of the caps |
| `arm_mount`, `arm_bolt_span`, `arm_hole_d`, `arm_mount_drop` | on / off, 20–200 mm, 3.3–10.5 mm, 8–100 mm | Two blind holes in the crossbar's front face: their spacing, their diameter (the tap drill: 6.8 for M8, 4.2 for M5) and how far below the top face they sit |
| `ledge_h`, `ledge_d` | 5–60 mm, 20–200 mm | Height of the ledge above the floor and how far it reaches in front of the base (ledged base only) |
| `ledge_seat_span`, `ledge_seat_pitch`, `ledge_seat_y`, `ledge_hole_d` | 50–1400 mm, 10–100 mm, 8–190 mm, 3.3–10.5 mm | The two ledge seats: distance between their centres, spacing of the two holes of each, distance of the hole line from the front face of the base, and the hole diameter (the tap drill: 5 for M6) |
| `rear_seats`, `rear_seat_x`, `rear_seat_px`, `rear_seat_py`, `rear_hole_d` | on / off, 0–700 mm, 10–300 mm, 10–280 mm, 3.3–10.5 mm | Rectangles of four blind holes in the top of the rear member, on either base: the offset of each of the two seats from the centre line (0 gives one seat), the pattern across and front to back, and the hole diameter (the tap drill: 6.8 for M8) |
| `tube_t` | 0–12 mm | Wall of the hollow members, base and crossbar (0 leaves them solid) |
| `collar_h`, `collar_t` | 0–200 mm, 3–20 mm | Height of the collar round each post above the rail (0 leaves it out), and its wall |
| `collar_screw_d` | 0 or 3.3–14 mm | Hole for each clamping screw through the collar's wall (the tap drill: 6.8 for M8, 8.5 for M10); 0 leaves them out |
| `rear_gap` | 0 or 3–200 mm | An open slot along the middle of the rear member, which makes it two (0 leaves it whole) |
| `bolt_access_d` | 0–60 mm | Hole in the top wall of the hollow crossbar over each post bolt; 0 leaves it out |
| `mid_member`, `mid_y`, `mid_d` | on / off, -700–900 mm, 30–300 mm | A third cross member: its centre line from the line of the posts (positive toward the front) and its depth |

## Constraints

- The rails keep at least 20 mm of window between them, and so do the rear and
  front members.
- Each socket stays clear of the foot holes at both ends of its rail.
- The socket leaves 5 mm of floor under the post, and the cap 5 mm of bar
  above it.
- A cap needs 3 mm of wall round the post; with no margin, set the cap to 0.
- The arm holes stay between the two posts and inside the height of the bar.
- A socket under 8 mm with no collar is flagged: it locates the post but barely
  braces it.
- Hollow members: the socket and the cap stay 2 mm shallower than the wall, or
  are 0; the bores keep 8 mm of height and 1 mm to each side of the bolts that
  cross them, and the rear seat and arm holes open into a bore, clear of its walls. A rule
  is checked in every mode, so `socket_depth` and `cap_depth` both have to suit
  `tube_t`, whichever member is on screen; the tube presets set both.
- A collar and its fit stay within the rail margin, and clear of the foot holes.
- The clamping screws keep 4 mm of collar above and below them, and 3 mm between
  the two in a wall.
- The middle member leaves 20 mm of window to the rear and front members.
- The slot leaves two rear members of at least 15 mm each, with 8 mm of bore when they
  are hollow, and the rear seat holes keep 3 mm to the slot, or 1 mm to the wall beside
  it.
- The bolt access hole is larger than the bolt's, stays 1 mm clear of the front and rear
  walls of the crossbar and 3 mm from its end. On a solid crossbar it is flagged.
- The ledge stays at least 5 mm below the top of the rails; its seat holes keep
  3 mm of material to each edge, fit the width of the base and do not overlap.
- The rear seats fit the depth of the rear member, stay between the rails
  (clear of the sockets and the foot holes) and do not overlap.

## Making it

The base is a flat frame: cut from plate or sheet goods on a router, welded
from four lengths of tube with the sockets added as plates, or printed in
sections for a small stand. The crossbar is a bar with two pockets and two
holes. Bolt each post through the hole on its axis into a threaded insert or
a plug in the end of the tube. Tap the clamping screws' holes, or weld a nut over
each where the collar's wall is thinner than the thread needs, and drive them
against the post evenly.

This cartridge is a geometry family, not a structural design. What a portal
can carry depends on the posts, the material, the joints and the floor, and a
tall frame under a side load can tip. Whoever builds and uses it has to
establish that it is strong and stable enough, and anchor or ballast it when
it is not.

## Interfaces

- **Post sockets** (`socket_a`, `socket_b`): the socket floors in the base,
  one per post, facing up.
- **Floor face and foot holes** (`floor`): the underside of the base.
- **Post caps** (`cap_a`, `cap_b`): the seats under the crossbar, facing down.
- **Crossbar top face** (`bar_top`): where an accessory bolts on.
- **Crossbar arm mount** (`arm_mount`): the front face at the line of the two
  holes, facing forward. Polarity female (the thread side). It carries the
  size key `m8-screw-joint` when `arm_hole_d` is 6.8 and `m5-screw-joint` at
  4.2, so an arm whose beam bolts carry the same key mates here.

- **Rear seats** (`rear_seat_a`, `rear_seat_b`): the top of the rear member at
  the centre of each hole rectangle, facing up. Polarity female. The key
  follows `rear_hole_d`: `m8-screw-joint` at 6.8, `m6-screw-joint` at 5,
  `m5-screw-joint` at 4.2, `m10-screw-joint` at 8.5; where the bolts pass on
  into nuts or a tapped plate inside, `m8-screw-joint` at 9 and
  `m6-screw-joint` at 6.6. The frame is on the face
  whether or not the holes are drilled; turn `rear_seats` on to drill them. With
  `rear_gap` set it stands over the middle of the slot, level with the two members.
- **Ledge seats** (`ledge_seat_a`, `ledge_seat_b`): the top of the ledge between
  the two holes of each seat, facing up. Polarity female; `m6-screw-joint` at a
  5 mm hole, `m5-screw-joint` at 4.2, `m8-screw-joint` at 6.8.
- The ledged base repeats the base's own interfaces under its part:
  `ledged_socket_a`, `ledged_socket_b`, `ledged_floor`, `ledged_rear_seat_a`,
  `ledged_rear_seat_b`.

A collar has no interface of its own: it is the socket continued upward, and the
post still seats on the socket floor, which is the top of the rail when
`socket_depth` is 0. Its clamping screws press on the post and mate nothing. No frame moves when the members are hollow
or a member is added.

The hole patterns are parameters, not a standard: a seat mates a partner only if
the partner's own bolt pattern has the same pitches, which the size key does not
check.

The sockets and caps carry the size key `square-tube-80mm` when `post_w` is
80. The key reads the width only: a square 80 mm post is covered, and a
rectangular post has no key yet.

## Licence

CERN-OHL-W-2.0. See `LICENSE`.
