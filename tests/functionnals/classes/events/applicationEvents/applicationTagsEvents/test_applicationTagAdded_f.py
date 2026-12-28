"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationTagAdded
    target = ApplicationTarget()
