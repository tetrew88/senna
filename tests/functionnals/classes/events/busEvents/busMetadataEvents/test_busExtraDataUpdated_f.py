"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_busExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusExtraDataUpdated
    target = BusTarget()
