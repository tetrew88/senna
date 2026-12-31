"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerDescriptionUpdated
    target = ElementManagerTarget()