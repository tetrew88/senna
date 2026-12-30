"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorTimeToLiveUpdated
    target = ExteriorTarget()