"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorTimeToLiveResetted
    target = ExteriorTarget()