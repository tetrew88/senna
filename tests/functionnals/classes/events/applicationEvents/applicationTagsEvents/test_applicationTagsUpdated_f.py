"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationTagsEvents.applicationTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationTagsUpdated
    target = ApplicationTarget()
