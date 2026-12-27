"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.messageMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageMetadataError
    target = MessageTarget()
