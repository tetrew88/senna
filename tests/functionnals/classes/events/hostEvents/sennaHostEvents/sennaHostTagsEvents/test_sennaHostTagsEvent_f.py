"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostTagsEvent
    target = SennaHostTarget()
