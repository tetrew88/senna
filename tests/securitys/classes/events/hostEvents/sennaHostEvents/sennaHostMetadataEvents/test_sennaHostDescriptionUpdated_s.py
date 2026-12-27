"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostDescriptionUpdated
    target = SennaHostTarget()
