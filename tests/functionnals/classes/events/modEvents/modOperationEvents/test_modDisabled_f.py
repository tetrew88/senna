"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_modDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModDisabled
    target = ModTarget()
