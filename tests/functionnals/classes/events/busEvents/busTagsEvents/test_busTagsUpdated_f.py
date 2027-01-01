"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_busTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusTagsUpdated
    target = BusTarget()
