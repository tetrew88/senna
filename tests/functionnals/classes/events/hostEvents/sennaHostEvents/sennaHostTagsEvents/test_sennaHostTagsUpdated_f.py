"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostTagsUpdated
    target = SennaHostTarget()
