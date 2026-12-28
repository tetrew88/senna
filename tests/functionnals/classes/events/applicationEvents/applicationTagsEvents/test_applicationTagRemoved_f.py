"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationTagRemoved
    target = ApplicationTarget()
