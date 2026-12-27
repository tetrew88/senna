"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostTagRemoved
    target = ExternalHostTarget()
