"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modAuthorized import *
from tests.commons.commonTargetEventTests_f import *

class Test_modAuthorized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModAuthorized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModAuthorized
    target = ModTarget()
