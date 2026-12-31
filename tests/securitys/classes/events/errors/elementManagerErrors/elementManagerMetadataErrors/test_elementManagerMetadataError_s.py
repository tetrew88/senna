"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.elementManagerMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerMetadataError
    target = ElementManagerTarget()