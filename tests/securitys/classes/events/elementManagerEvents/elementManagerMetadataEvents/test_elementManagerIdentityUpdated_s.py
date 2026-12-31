"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerIdentityUpdated
    target = ElementManagerTarget()