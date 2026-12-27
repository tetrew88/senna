"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventExtraDataUpdated
    target = EventTarget()
