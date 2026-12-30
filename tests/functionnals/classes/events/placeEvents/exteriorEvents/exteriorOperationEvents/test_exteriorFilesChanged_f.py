"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorFilesChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorFilesChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorFilesChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorFilesChanged
    target = ExteriorTarget()