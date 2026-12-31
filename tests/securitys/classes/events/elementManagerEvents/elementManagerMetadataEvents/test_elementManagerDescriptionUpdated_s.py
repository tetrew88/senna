"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerDescriptionUpdated
    target = ElementManagerTarget()