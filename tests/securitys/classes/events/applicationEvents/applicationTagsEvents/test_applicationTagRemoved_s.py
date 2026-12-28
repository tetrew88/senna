"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationTagRemoved
    target = ApplicationTarget()
