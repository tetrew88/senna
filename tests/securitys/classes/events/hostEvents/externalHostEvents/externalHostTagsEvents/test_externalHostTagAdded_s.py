"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostTagAdded
    target = ExternalHostTarget()
