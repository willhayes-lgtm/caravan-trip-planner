ALTER TABLE caravan_payload_items ADD COLUMN position TEXT NOT NULL DEFAULT 'unassigned' CHECK(position IN ('unassigned','front','mid','rear'));
