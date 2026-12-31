"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerExtraDataUpdated
    target = ElementManagerTarget()