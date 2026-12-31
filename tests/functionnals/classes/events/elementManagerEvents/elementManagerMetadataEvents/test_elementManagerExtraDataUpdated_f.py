"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerExtraDataUpdated
    target = ElementManagerTarget()