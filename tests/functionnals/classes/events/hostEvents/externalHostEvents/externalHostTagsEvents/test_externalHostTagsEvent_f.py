"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostTagsEvent
    target = ExternalHostTarget()
