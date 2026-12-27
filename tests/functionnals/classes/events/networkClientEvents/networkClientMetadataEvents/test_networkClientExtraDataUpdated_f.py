"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientExtraDataUpdated
    target = NetworkClientTarget()
