"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorRenamed import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorRenamed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorRenamed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorRenamed
    target = ExteriorTarget()