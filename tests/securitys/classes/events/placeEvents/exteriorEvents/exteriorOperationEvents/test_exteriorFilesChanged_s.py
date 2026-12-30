"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorFilesChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorFilesChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorFilesChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorFilesChanged
    target = ExteriorTarget()