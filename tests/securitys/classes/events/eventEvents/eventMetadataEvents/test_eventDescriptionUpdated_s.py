"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventDescriptionUpdated
    target = EventTarget()
