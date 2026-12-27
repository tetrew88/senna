"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventDescriptionUpdated
    target = EventTarget()
