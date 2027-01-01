"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_busDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusDescriptionUpdated
    target = BusTarget()
