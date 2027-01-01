"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_busSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusSourceNameUpdated
    target = BusTarget()
