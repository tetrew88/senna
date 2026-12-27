"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventExtraDataUpdated
    target = EventTarget()
