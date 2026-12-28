"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationTagsUpdated
    target = ApplicationTarget()
