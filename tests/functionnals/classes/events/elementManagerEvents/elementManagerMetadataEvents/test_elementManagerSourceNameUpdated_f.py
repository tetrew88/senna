"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerSourceNameUpdated
    target = ElementManagerTarget()