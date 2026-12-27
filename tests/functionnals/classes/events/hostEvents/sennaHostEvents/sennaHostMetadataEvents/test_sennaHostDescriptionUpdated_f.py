"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostDescriptionUpdated
    target = SennaHostTarget()
