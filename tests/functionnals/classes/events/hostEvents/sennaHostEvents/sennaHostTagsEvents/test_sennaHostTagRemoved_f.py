"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostTagRemoved
    target = SennaHostTarget()
