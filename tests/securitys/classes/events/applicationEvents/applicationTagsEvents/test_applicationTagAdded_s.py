"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationTagAdded
    target = ApplicationTarget()
