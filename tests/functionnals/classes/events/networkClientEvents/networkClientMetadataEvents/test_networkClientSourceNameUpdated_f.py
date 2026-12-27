"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientSourceNameUpdated
    target = NetworkClientTarget()
