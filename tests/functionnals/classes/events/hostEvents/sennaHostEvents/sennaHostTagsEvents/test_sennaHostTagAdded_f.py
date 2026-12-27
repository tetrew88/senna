"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostTagAdded
    target = SennaHostTarget()
