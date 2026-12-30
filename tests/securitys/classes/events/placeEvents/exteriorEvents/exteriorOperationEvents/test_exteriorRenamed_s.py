"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorRenamed
    target = ExteriorTarget()