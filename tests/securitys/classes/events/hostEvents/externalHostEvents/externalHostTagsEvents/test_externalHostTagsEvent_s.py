"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostTagsEvent
    target = ExternalHostTarget()
