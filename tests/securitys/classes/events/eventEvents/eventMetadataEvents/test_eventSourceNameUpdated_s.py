"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventSourceNameUpdated
    target = EventTarget()
