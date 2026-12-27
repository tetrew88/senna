"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventIdentityUpdated
    target = EventTarget()
