"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostExtraDataUpdated
    target = SennaHostTarget()
