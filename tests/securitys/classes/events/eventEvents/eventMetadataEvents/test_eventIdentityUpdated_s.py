"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventIdentityUpdated
    target = EventTarget()
